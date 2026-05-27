# Python 数据分析完整课程大纲

## 阶段一：Python 基础强化（2-3 周）

### 1.1 数据类型与操作
- `int`, `float`, `str`, `bool` 深入：不可变性、内存模型
- `list` vs `tuple` vs `set` vs `dict`：选型决策树
- 字符串方法大全：`split/join/strip/replace/find/format/f-string`
- 列表操作：切片、`append/extend/insert/pop/remove`、排序 `sort/sorted` 与 `key` 参数
- 字典操作：`get/setdefault/update/items/keys/values`、字典推导式
- 集合操作：交集、并集、差集、对称差
- `collections` 模块：`defaultdict`, `Counter`, `namedtuple`, `deque`

### 1.2 控制流
- `if/elif/else`、三元表达式 `x if cond else y`
- `for/while`、`break/continue/else` 在循环中的用法
- `enumerate`, `zip`, `range` 的正确使用
- `try/except/else/finally` 异常处理

### 1.3 函数
- 参数类型：位置参数、默认参数、`*args`、`**kwargs`、keyword-only
- 作用域规则：LEGB（Local → Enclosing → Global → Built-in）
- `lambda` 表达式：何时用，何时不用
- 闭包与函数工厂
- 常用内置函数：`map/filter/reduce/sorted/any/all`

### 1.4 推导式与生成器
- 列表推导式 `[x for x in seq if cond]`
- 字典推导式、集合推导式
- 生成器表达式 vs 列表推导式（内存权衡）
- `yield` 与生成器函数
- `itertools` 模块：`chain/groupby/combinations/product/islice`

### 1.5 面向对象基础
- `class` 定义、`__init__`、`self`
- 实例方法 vs 类方法 vs 静态方法
- 属性装饰器 `@property`、`@setter`
- 魔术方法：`__str__`, `__repr__`, `__len__`, `__getitem__`, `__iter__`
- 继承与多态（理解即可，不深入）

### 1.6 装饰器与上下文管理器
- 装饰器本质：高阶函数
- 带参数的装饰器
- `functools.wraps` 的作用
- `with` 语句与 `__enter__/__exit__`
- `contextlib.contextmanager`

### 1.7 文件 IO 与数据处理基础
- `open/read/write`、文件模式、编码处理
- `csv` 模块读写
- `json` 模块序列化
- `pathlib.Path` 操作文件和目录
- `os/os.path/shutil` 常用操作

---

## 阶段二：NumPy 数值计算（2 周）

### 2.1 ndarray 基础
- 创建数组：`array/zeros/ones/arange/linspace/random`
- 属性：`shape/ndim/dtype/size`
- 索引与切片：一维、二维、多维、花式索引、布尔索引
- 重塑：`reshape/resize/ravel/flatten/transpose`

### 2.2 通用函数（ufunc）
- 算术运算、比较运算、逻辑运算
- `np.where` 条件选择
- `np.select` 多条件
- `np.clip` 裁剪
- 聚合函数：`sum/mean/std/min/max/argmin/argmax/cumsum`

### 2.3 广播机制
- 广播三规则（维度对齐→形状1→不匹配则错）
- 实战：归一化、标准化、特征缩放

### 2.4 线性代数基础
- `dot/@` 矩阵乘法
- `linalg.inv/det/eig/svd`
- 解线性方程组

### 2.5 实战技巧
- 向量化替代循环（性能对比）
- `np.vectorize` 与 `np.apply_along_axis`
- 缺失值处理：`np.nan/np.isnan/np.nanmean`
- 数据分箱：`np.digitize/histogram`
- 集合操作：`np.unique/in1d/intersect1d/setdiff1d`

---

## 阶段三：Pandas 数据分析（3 周）

### 3.1 数据结构
- Series：创建、索引、操作
- DataFrame：创建、查看（head/info/describe/shape/columns/dtypes）
- 索引对象：`Index/MultiIndex`

### 3.2 数据读取与写入
- `read_csv/read_excel/read_json/read_sql`
- 编码处理、分隔符、表头、跳过行
- `to_csv/to_excel/to_json`
- 分块读取大文件 `chunksize`

### 3.3 数据选择与过滤
- `loc`（标签索引）vs `iloc`（位置索引）vs `at/iat`
- 布尔过滤：单条件、多条件（`& | ~`）
- `query()` 方法
- `isin/between/where/mask`

### 3.4 数据清洗
- 缺失值：`isna/fillna/dropna/interpolate`
- 重复值：`duplicated/drop_duplicates`
- 类型转换：`astype/to_numeric/to_datetime`
- 字符串处理：`str.split/str.contains/str.extract/str.replace`
- 异常值检测：IQR 法、Z-score 法

### 3.5 数据变换
- `apply/map/applymap` 的使用场景
- `cut/pd.cut`（等距分箱）vs `qcut`（等频分箱）
- `get_dummies` 独热编码
- `pivot_table/pivot` 数据透视
- `melt` 宽变长、`stack/unstack`

### 3.6 分组聚合
- `groupby` 基础：`sum/mean/count/std`
- `agg` 多函数聚合
- `transform` 保持原形状
- `filter` 按组过滤
- 自定义聚合函数

### 3.7 合并与连接
- `concat` 轴向拼接
- `merge` 类 SQL 连接（inner/left/right/outer）
- `join` 基于索引连接
- 对比四种合并方式的适用场景

### 3.8 时间序列
- 时间索引：`DatetimeIndex/PeriodIndex`
- `resample` 重采样（升采样/降采样）
- `shift/diff/pct_change` 位移与变化率
- `rolling/expanding/ewm` 窗口函数
- 时区处理与转换

---

## 阶段四：数据可视化（1-2 周）

### 4.1 Matplotlib 基础
- figure/axes 层次结构
- 折线图、散点图、柱状图、直方图、箱线图
- 子图布局：`subplot/subplots/GridSpec`
- 样式设置：颜色、线型、标记、图例、标题
- 中文显示解决方案

### 4.2 Seaborn 统计可视化
- 分布图：`histplot/kdeplot/boxplot/violinplot`
- 关系图：`scatterplot/lineplot/regplot`
- 分类图：`barplot/countplot/pointplot`
- 矩阵图：`heatmap/clustermap`
- 分面网格：`FacetGrid/PairGrid/pairplot`

---

## 阶段五：机器学习基础（3-4 周）

### 5.1 数据预处理
- 标准化 vs 归一化：`StandardScaler/MinMaxScaler/RobustScaler`
- 缺失值处理策略：均值/中位数/众数/KNN 填充
- 类别编码：`OneHotEncoder/LabelEncoder/OrdinalEncoder`
- 特征构造：多项式特征、交互特征、分箱
- 训练集/验证集/测试集划分：`train_test_split`
- 数据泄露问题识别与防范

### 5.2 监督学习——回归
- 线性回归：理论直觉、`LinearRegression`
- 正则化：Ridge（L2）、Lasso（L1）、ElasticNet
- 评估指标：MSE、RMSE、MAE、R²
- 过拟合 vs 欠拟合诊断
- 学习曲线与验证曲线

### 5.3 监督学习——分类
- 逻辑回归：`LogisticRegression`，sigmoid 直觉
- 决策树：`DecisionTreeClassifier`，信息增益/Gini
- 随机森林：`RandomForestClassifier`，Bagging 思想
- 评估指标：准确率、精确率、召回率、F1、AUC-ROC
- 混淆矩阵解读
- 特征重要性

### 5.4 无监督学习——聚类
- K-Means：原理、肘部法则、轮廓系数
- DBSCAN：密度聚类、参数选择
- 层次聚类：`AgglomerativeClustering`、树状图
- 聚类结果评估：轮廓系数、Davies-Bouldin 指数
- 实战：客户分群、文本聚类

### 5.5 无监督学习——降维
- PCA：主成分分析、方差解释率
- t-SNE：可视化用，不能用于特征工程
- 降维 vs 特征选择的区别

### 5.6 模型选择与调参
- 交叉验证：`cross_val_score/cross_validate`
- 网格搜索：`GridSearchCV`
- 随机搜索：`RandomizedSearchCV`
- Pipeline 构建
- 防止数据泄露：Pipeline 内预处理

### 5.7 特征工程
- 特征选择：方差过滤、卡方检验、互信息、`SelectKBest`
- RFECV 递归特征消除
- 特征重要性 from 树模型
- 业务特征构造思路

---

## 阶段六：综合实战项目（2-3 周）

详见 `references/projects.md`，每个项目覆盖完整的"数据获取→清洗→分析→建模→结论"链路。
