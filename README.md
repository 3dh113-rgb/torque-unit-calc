# torque-unit-calc

扭矩单位换算：N·m、lbf·ft、lbf·in、kgf·m、kgf·cm。

Convert torque units: N·m, lbf·ft, lbf·in, kgf·m, kgf·cm.

## Features / 功能

- 常用工程扭矩单位互转
- `--show-factors` 显示换算到 N·m 的系数

## Factors / 换算系数

```
1 N·m    = 1 N·m
1 lbf·ft = 1.3558179483314004 N·m
1 lbf·in = 0.1129848290276167 N·m
1 kgf·m  = 9.80665 N·m   (g₀ = 9.80665 m/s²)
1 kgf·cm = 0.0980665 N·m
```

**仅单位换算，不是紧固件拧紧指南，也不做强度判断。**  
**Unit conversion only — not a fastener tightening guide and no strength claims.**

## Requirements / 依赖

Python 3.9+ (stdlib only).

## Usage / 用法

```bash
python3 torque_unit_calc.py --value 10 --from "N·m" --to "lbf·ft"
python3 torque_unit_calc.py --value 1 --from kgfm --to nm --show-factors
python3 torque_unit_calc.py --value 100 --from "lbf·in" --to "N·m"
```

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu
