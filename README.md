# pairwise-gaussian-splat-ordering

## 领域

游戏、图形与多媒体

## 主题

高斯泼溅排序与透明合成

## 说明

排序版本同步、深度分层稳定排序、分块包围覆盖。

初始状态下 `graphics/splat_sort.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
