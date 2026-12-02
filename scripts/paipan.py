#!/usr/bin/env python3
"""精确排盘：节气定月、真太阳时校正、藏干十神、大运流年。
用法: python3 paipan.py 1998-08-02 07:13 女 [--lng 120.15] [--sect 1|2]
--lng 出生地经度(东经)，给了就按「经度差×4分钟+均时差」校正为真太阳时（假设输入为东八区北京时间）
--sect 子时换日：1=晚子时(23点后)日柱算次日(默认,传统) 2=晚子时日柱仍算当日
依赖: pip install --user --break-system-packages lunar-python
"""
import sys, argparse, datetime
from lunar_python import Solar
from lunar_python.util import LunarUtil

p = argparse.ArgumentParser()
p.add_argument('date'); p.add_argument('time'); p.add_argument('gender', choices=['男', '女'])
p.add_argument('--lng', type=float); p.add_argument('--sect', type=int, default=1)
a = p.parse_args()
dt = datetime.datetime.fromisoformat(f"{a.date} {a.time}")
if a.lng is not None:
    import math
    B = 2 * math.pi * (dt.timetuple().tm_yday - 81) / 364
    eot = 9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B)  # 均时差(分钟)
    off = (a.lng - 120) * 4 + eot
    dt += datetime.timedelta(minutes=off)
    if a.lng is None: pass
    print(f"真太阳时校正: 经度{a.lng} → {off:+.0f} 分钟 → {dt:%Y-%m-%d %H:%M}")
s = Solar.fromYmdHms(dt.year, dt.month, dt.day, dt.hour, dt.minute, 0)
l = s.getLunar(); e = l.getEightChar(); e.setSect(a.sect)
print(f"公历 {s.toYmdHms()}  农历 {l.toString()}  节气区间: {l.getPrevJieQi(True).getName()} {l.getPrevJieQi(True).getSolar().toYmdHms()} → {l.getNextJieQi(True).getName()} {l.getNextJieQi(True).getSolar().toYmdHms()}")
mins = dt.hour * 60 + dt.minute
gap = abs(mins % 120 - 60)
if gap <= 15:
    print(f"⚠ 真太阳时距时辰交界仅 {gap} 分钟：经度差 0.25°≈1 分钟、登记时间常取整，时柱不可靠。必须两柱并排分析，问区县并用定时题（性格/事件）定时")
cols = [('年', e.getYear(), e.getYearShiShenGan(), e.getYearHideGan(), e.getYearShiShenZhi(), e.getYearDiShi(), e.getYearNaYin()),
        ('月', e.getMonth(), e.getMonthShiShenGan(), e.getMonthHideGan(), e.getMonthShiShenZhi(), e.getMonthDiShi(), e.getMonthNaYin()),
        ('日', e.getDay(), '日主', e.getDayHideGan(), e.getDayShiShenZhi(), e.getDayDiShi(), e.getDayNaYin()),
        ('时', e.getTime(), e.getTimeShiShenGan(), e.getTimeHideGan(), e.getTimeShiShenZhi(), e.getTimeDiShi(), e.getTimeNaYin())]
print("\n柱 | 干支 | 干十神 | 藏干(本/中/余) | 藏干十神 | 日主于此支长生 | 纳音")
for c in cols:
    print(f"{c[0]} | {c[1]} | {c[2]} | {'/'.join(c[3])} | {'/'.join(c[4])} | {c[5]} | {c[6]}")
print(f"\n日柱旬空: {e.getDayXunKong()}  年柱旬空: {e.getYearXunKong()}  胎元 {e.getTaiYuan()}  命宫 {e.getMingGong()}")
yun = e.getYun(1 if a.gender == '男' else 0)
print(f"\n大运{'顺' if yun.isForward() else '逆'}排，出生后 {yun.getStartYear()}年{yun.getStartMonth()}月{yun.getStartDay()}天 起运（交运 {yun.getStartSolar().toYmd()}）")
this = datetime.date.today().year
for d in yun.getDaYun()[1:10]:
    mark = ' ← 当前' if d.getStartYear() <= this <= d.getEndYear() else ''
    print(f"  {d.getStartAge():>2}岁 {d.getStartYear()}-{d.getEndYear()} {d.getGanZhi()}{mark}")
print("\n近年流年: " + '  '.join(f"{y}{LunarUtil.GAN[(y-4)%10+1]}{LunarUtil.ZHI[(y-4)%12+1]}" for y in range(this - 1, this + 4)))
