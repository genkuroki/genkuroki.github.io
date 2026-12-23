# A1

複素数体 $\mathbb{C}$ 上の形式的ローラン級数体 $\mathbb{C}((t))$ の代数閉包は、**ピュイズー級数体（field of Puiseux series）**


$$P = \mathbb{C}\langle\langle t \rangle\rangle := \bigcup_{n=1}^{\infty} \mathbb{C}((t^{1/n}))$$


である（**ピュイズーの定理 / Puiseux's theorem**）。

---

## 1. 構成と定義

### 形式的ローラン級数体 $\mathbb{C}((t))$

$\mathbb{C}[[t]]$ を $\mathbb{C}$ 係数の形式的べき級数環とし、その商体 $\mathbb{C}((t)) = \mathbb{C}[[t]][t^{-1}]$ を形式的ローラン級数体という。元は


$$f(t) = \sum_{k=m}^{\infty} c_k t^k \quad (m \in \mathbb{Z},\ c_k \in \mathbb{C})$$


の形に書ける。$f \neq 0$ に対し、$c_k \neq 0$ となる最小の整数 $k$ を **$t$-進付値**といい、$v_t(f)$ と書く（$v_t(0) = +\infty$）。

### ピュイズー級数体 $P$ の構成

各正整数 $n$ に対し、不定元 $t^{1/n}$ を $(t^{1/n})^n = t$ を満たすようにとる。$m \mid n$ のとき、$t^{1/m} \mapsto (t^{1/n})^{n/m}$ によって自然な体の埋め込み $\mathbb{C}((t^{1/m})) \hookrightarrow \mathbb{C}((t^{1/n}))$ が定まる。この帰納的極限（合併）として


$$P = \bigcup_{n=1}^{\infty} \mathbb{C}((t^{1/n}))$$


を定義する。$P$ の元は、共通の分母 $n \in \mathbb{Z}_{>0}$ と整数 $m \in \mathbb{Z}$ を用いて


$$\sum_{k=m}^{\infty} c_k t^{k/n} \quad (c_k \in \mathbb{C})$$


と表される形式的級数（有理数指数をもち、指数の分母が有界かつ下に有界な級数）全体である。任意の2元 $x \in \mathbb{C}((t^{1/n_1})), y \in \mathbb{C}((t^{1/n_2}))$ は共通の体 $\mathbb{C}((t^{1/(n_1 n_2)}))$ に属するため、$P$ は体となる。

---

## 2. ピュイズーの定理の証明（Self-Contained）

**定理（Puiseux）：** $P = \bigcup_{n=1}^{\infty} \mathbb{C}((t^{1/n}))$ は $\mathbb{C}((t))$ の代数閉包である。

証明には、次の**ヘンゼルの補題**を用いる。

### 補題（ヘンゼルの補題 / Hensel's Lemma）

$F(Y) \in \mathbb{C}[[t]][Y]$ を次数 $d$ のモニック多項式とし、$\bar{F}(Y) := F(Y) \bmod t \in \mathbb{C}[Y]$ とおく。もし $\bar{F}(Y)$ が $\mathbb{C}[Y]$ において


$$\bar{F}(Y) = g_0(Y) h_0(Y)$$


と互いに素なモニック多項式 $g_0, h_0$（$\deg g_0 = r \ge 1$, $\deg h_0 = s \ge 1$, $r+s = d$）の積に分解されるならば、$G(Y), H(Y) \in \mathbb{C}[[t]][Y]$ なるモニック多項式が存在して


$$F(Y) = G(Y) H(Y), \quad G \equiv g_0 \pmod t, \quad H \equiv h_0 \pmod t$$


を満たす。

**証明：**
各 $k \ge 0$ に対し、次数 $r, s$ のモニック多項式 $g_k, h_k \in \mathbb{C}[[t]][Y]$ であって


$$F(Y) \equiv g_k(Y) h_k(Y) \pmod{t^{k+1}}$$


および $g_{k+1} \equiv g_k \pmod{t^{k+1}}$、$h_{k+1} \equiv h_k \pmod{t^{k+1}}$ を満たすものを帰納法で構成する。

$k=0$ は仮定そのものである。$k$ まで構成されたとする。$F - g_k h_k$ は $t^{k+1}$ で割り切れるので、ある $R(Y) \in \mathbb{C}[Y]$ に対して


$$F(Y) - g_k(Y) h_k(Y) \equiv t^{k+1} R(Y) \pmod{t^{k+2}}$$


と書ける。$F$ と $g_k h_k$ はともに次数 $d$ のモニック多項式なので、$\deg R < d = r+s$ である。

$\gcd(g_0, h_0) = 1$ より、ベズーの等式から $u h_0 + v g_0 = R$ となる $u, v \in \mathbb{C}[Y]$ が存在する。$u$ を $g_0$ で割った余りを $a$ とし（$u = q g_0 + a$, $\deg a < r$）、$b = v + q h_0$ とおけば、


$$a(Y) h_0(Y) + b(Y) g_0(Y) = R(Y)$$


となる。ここで $\deg(a h_0) < r+s$ かつ $\deg R < r+s$ なので $\deg(b g_0) < r+s$、すなわち $\deg b < s$ である。

そこで $g_{k+1} := g_k + t^{k+1} a$、$h_{k+1} := h_k + t^{k+1} b$ とおけば、$\deg a < r, \deg b < s$ より次数とモニック性は保たれ、


$$\begin{aligned} F - g_{k+1} h_{k+1} &= (F - g_k h_k) - t^{k+1}(a h_k + b g_k) - t^{2k+2} ab \\ &\equiv t^{k+1}(R - a h_0 - b g_0) = 0 \pmod{t^{k+2}} \end{aligned}$$


となる（$g_k \equiv g_0, h_k \equiv h_0 \pmod t$ を用いた）。

各 $Y^j$ の係数は $t$-進位相で収束するため、極限 $G = \lim_{k\to\infty} g_k$, $H = \lim_{k\to\infty} h_k \in \mathbb{C}[[t]][Y]$ が定まり、$F = GH$ を満たす。$\square$

---

### 主定理の証明

$P$ が $\mathbb{C}((t))$ の代数拡大であること、および $P$ が代数閉体であることの2点を示す。

#### Step 1：$P$ は $\mathbb{C}((t))$ の代数拡大である

任意の $x \in P$ はある $n \ge 1$ に対して $\mathbb{C}((t^{1/n}))$ に属する。体 $\mathbb{C}((t^{1/n}))$ は $\mathbb{C}((t))$ 上 $t^{1/n}$ で生成され、$t^{1/n}$ は多項式 $X^n - t \in \mathbb{C}((t))[X]$ の根であるから、拡大次数 $[\mathbb{C}((t^{1/n})) : \mathbb{C}((t))] \le n < \infty$ である。したがって $x$ は $\mathbb{C}((t))$ 上代数的である。

#### Step 2：$P$ は代数閉体である

$P$ 係数の任意の次数 $d \ge 1$ のモニック多項式 $f(Y) \in P[Y]$ が $P$ 内に根をもつことを、次数 $d$ に関する帰納法で示す。$d=1$ のときは明らか。$d \ge 2$ とし、次数が $d$ 未満のモニック多項式はすべて $P$ に根をもつと仮定する。

1. **係数の分母を揃える：**
$f(Y)$ の係数は有限個なので、共通の $n \ge 1$ が存在して $f(Y) \in \mathbb{C}((t^{1/n}))[Y]$ となる。変数 $s := t^{1/n}$ とおくと、$f(Y) \in \mathbb{C}((s))[Y]$ かつ $P = \bigcup_{m=1}^\infty \mathbb{C}((s^{1/m}))$ である。
2. **チルンハウス変換（$Y^{d-1}$ の項を消去）：**
$f(Y) = Y^d + a_{d-1} Y^{d-1} + \dots + a_0$ とおく。$\mathrm{char}(\mathbb{C}) = 0$ より $d \neq 0$ なので、$Y = \tilde{Y} - \frac{a_{d-1}}{d}$ と変数変換することで、最初から $a_{d-1} = 0$ と仮定して一般性を失わない：

$$f(Y) = Y^d + a_{d-2} Y^{d-2} + \dots + a_0 \in \mathbb{C}((s))[Y].$$



もしすべての $i$ で $a_i = 0$ ならば $Y=0$ が根となるので証明は終わる。以下、ある $a_i \neq 0$ が存在するとする。
3. **付値によるスケーリング：**
有理数 $\mu$ を

$$\mu := \min_{0 \le i \le d-2} \frac{v_s(a_i)}{d - i} \in \mathbb{Q}$$



と定義する（$a_i = 0$ のときは $v_s(a_i) = +\infty$）。既約分数表示 $\mu = \frac{p}{q}$ ($p \in \mathbb{Z}, q \in \mathbb{Z}_{>0}$) をとり、新たな変数 $u := s^{1/q} \in P$（すなわち $s = u^q$）を導入する。このとき $v_u(a_i) = q v_s(a_i)$ である。
さらに $Y = u^p Z$ とおき、多項式

$$g(Z) := u^{-dp} f(u^p Z) = Z^d + \sum_{i=0}^{d-2} b_i Z^i, \quad b_i := a_i u^{-(d-i)p}$$



を考える。各 $b_i$ の $u$-進付値は

$$v_u(b_i) = q v_s(a_i) - (d-i)p = q(d-i)\left(\frac{v_s(a_i)}{d-i} - \mu\right) \ge 0$$



であり、$\mu$ の最小性から**少なくとも1つの $i_0 \in \{0, \dots, d-2\}$ に対して $v_u(b_{i_0}) = 0$** となる。よって $g(Z) \in \mathbb{C}[[u]][Z]$ であり、$\bar{g}(Z) := g(Z) \bmod u \in \mathbb{C}[Z]$ は $Z^{i_0}$ の係数が非ゼロである。
4. **ヘンゼルの補題の適用：**
$\mathbb{C}$ は代数閉体なので、$\bar{g}(Z)$ は $\mathbb{C}[Z]$ で一次式の積に分解する。もし $\bar{g}(Z)$ がただ1つの根 $c \in \mathbb{C}$ しかもたないとすると、$\bar{g}(Z) = (Z - c)^d$ となる。このとき $Z^{d-1}$ の係数は $-dc$ であるが、$b_{d-1} = 0$ かつ $\mathrm{char}(\mathbb{C}) = 0$ より $c = 0$、すなわち $\bar{g}(Z) = Z^d$ となる。これは $b_{i_0} \bmod u \neq 0$ に矛盾する。
したがって $\bar{g}(Z)$ は少なくとも2つの相異なる根をもち、互いに素なモニック多項式 $g_0, h_0 \in \mathbb{C}[Z]$（$1 \le \deg g_0, \deg h_0 < d$）の積 $\bar{g}(Z) = g_0(Z) h_0(Z)$ に分解される。
補題（ヘンゼルの補題）より、$g(Z) = G(Z) H(Z)$ となる次数 $d$ 未満のモニック多項式 $G, H \in \mathbb{C}[[u]][Z] \subset P[Z]$ が存在する。帰納法の仮定により $G(Z)$ は $P$ に根 $z_0$ をもつ。このとき $y_0 := u^p z_0 \in P$ は $f(y_0) = u^{dp} g(z_0) = 0$ を満たす。$\square$

> **補足（正標数の場合）：** 上の証明では「チルンハウス変換」と「$-dc = 0 \Rightarrow c = 0$」の2箇所で $\mathrm{char}(\mathbb{C}) = 0$ を本質的に使用した。実際、標数 $p > 0$ の代数閉体 $k$ 上では、アルティン・シュライアー方程式 $Y^p - Y - t^{-1} = 0$ の根 $y = t^{-1/p} + t^{-1/p^2} + t^{-1/p^3} + \dots$ は指数の分母が非有界になるため、ピュイズー級数体では代数閉にならない。

---

## 3. 応用例

### 1. 代数曲線の特異点解析（局所分枝とニュートン多角形）

平面代数曲線 $C: F(x, y) = 0$（$F \in \mathbb{C}[x, y]$）の原点付近の局所構造を調べる際、$F(x, y)$ を $\mathbb{C}((x))[y]$ の多項式とみなす。ピュイズーの定理により、$F(x, y) = 0$ の根は


$$y = \sum_{k=m}^{\infty} c_k x^{k/n}$$


というピュイズー級数として展開できる（収束半径も正になる）。

* **例（尖点 / cusp）：** $y^2 - x^3 = 0$ は $y = \pm x^{3/2}$ となり、原点で1つの局所分枝（branch）をもつ。
* **例（節点 / node）：** $y^2 - x^2 - x^3 = 0$ は $y = \pm x \sqrt{1+x} = \pm (x + \frac{1}{2}x^2 - \frac{1}{8}x^3 + \dots)$ となり、2つの滑らかな分枝が交差していることがわかる。

これにより、特異点の位相型（結び目・絡み目としての構造）、交点数、ミルナー数などの不変量を計算できる。

### 2. 複素解析とリーマン面の分岐被覆

代数方程式 $F(z, w) = 0$ が定める多価関数 $w(z)$ のリーマン面 $X \to \mathbb{P}^1(\mathbb{C})$ を考える。分岐点 $z = 0$ の周りでは、$w(z)$ のピュイズー展開 $w = \sum c_k z^{k/n}$ が局所座標 $t = z^{1/n}$ を与える。$z$ が原点の周りを1周すると $t \mapsto e^{2\pi i / n} t$ と変換されるため、ピュイズー展開の分母 $n$ がそのまま分岐指数（ramification index）および局所モノドロミーの位数と一致する。

### 3. 行列の摂動論（固有値の解析的摂動）

パラメータ $t$ に正則に依存する $N \times N$ 行列 $A(t)$ の固有値 $\lambda(t)$ は、特性多項式 $\det(\lambda I - A(t)) = 0$ の根である。固有値が縮退していない点では $\lambda(t)$ は $t$ のべき級数になるが、非エルミート行列の縮退点（例外点 / exceptional point）では、固有値は $t^{1/n}$ のピュイズー級数として展開される（例：$A(t) = \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix}$ の固有値は $\lambda(t) = \pm t^{1/2}$）。量子力学や光学の非エルミート系における感度増強の解析に用いられる。

### 4. トロピカル幾何学（Tropical Geometry）

ピュイズー級数体 $P$ には自然な非アルキメデス付値 $v: P^\times \to \mathbb{Q}$（最低次の指数を返す写像）が備わっている。$P$ 上の代数多様体 $V \subset (P^\times)^n$ の各点に座標ごとの付値 $v$ を施した像の閉包 $\mathrm{Trop}(V) \subset \mathbb{R}^n$ は、多面体複体（トロピカル多様体）になる。$P$ が代数閉体かつ付値群 $\mathbb{Q}$ が $\mathbb{R}$ で稠密であるため、代数幾何学の定理（交点理論やベズーの定理など）を組合せ論的なトロピカル幾何学へ翻訳する標準的な基礎体として使われる。

----------

# A2

標数 $p > 0$ の代数閉体 $k$ 上の形式的ローラン級数体 $k((t))$ では、**ピュイズー級数体 $\bigcup_{n \ge 1} k((t^{1/n}))$ は代数閉体にならない**。

代わりに、指数集合に「整列集合」を許した**ハーン級数体（Hahn series）** $k((t^{\mathbb{Q}}))$ が代数閉体となり、$k((t))$ の代数閉包はその部分体として実現される。

---

## 1. なぜピュイズー級数体では足りないのか？（野生分岐）

標数 $0$ ではすべての有限次拡大が**順分岐**（分岐指数が標数で割り切れない）であったのに対し、標数 $p > 0$ では野生分岐（wild ramification）が生じる。

### 反例：アルティン・シュライアー方程式

$k((t))$ 上の多項式


$$f(Y) = Y^p - Y - t^{-1} = 0$$


を考える。この方程式の形式的な根は


$$y = t^{-1/p} + t^{-1/p^2} + t^{-1/p^3} + \cdots = \sum_{n=1}^{\infty} t^{-1/p^n}$$


である。実際、標数 $p$ では $(a+b)^p = a^p + b^p$ なので、


$$y^p = \sum_{n=1}^{\infty} t^{-1/p^{n-1}} = t^{-1} + \sum_{n=1}^{\infty} t^{-1/p^n} = t^{-1} + y$$


となり、確かに $y^p - y - t^{-1} = 0$ を満たす（他の根は $y + c$ ($c \in \mathbb{F}_p$)）。

この根 $y$ の指数の集合 $\left\{-\frac{1}{p}, -\frac{1}{p^2}, -\frac{1}{p^3}, \dots\right\}$ を見ると、

1. **分母が非有界**（$p, p^2, p^3, \dots$）であるため、どの $\mathbb{C}((t^{1/n}))$ の類似体 $k((t^{1/n}))$ にも入らない。
2. 指数は $0$ に収束する（集積点をもつ）。

しかし、この集合は**整列集合（well-ordered set）**（空でない任意の部分集合が最小元をもつ）になっている。

---

## 2. 代数閉体の構成：ハーン級数体 $k((t^{\mathbb{Q}}))$

上記の反例を収容するために、指数の条件を「分母が有界」から「整列集合」へと緩和したものが**ハーン級数体**（または一般化べき級数体 / Mal'cev–Neumann 級数体）である。

### 定義

形式的な和


$$f = \sum_{q \in \mathbb{Q}} c_q t^q \quad (c_q \in k)$$


であって、その**台（support）**


$$\mathrm{supp}(f) := \{q \in \mathbb{Q} \mid c_q \neq 0\}$$


が $\mathbb{Q}$ の通常の順序に関して**整列集合**であるもの全体を $k((t^{\mathbb{Q}}))$ と書く。

* **乗法が定義できる理由：** 2つの整列集合 $A, B \subset \mathbb{Q}$ に対し、和集合 $A + B$ も整列集合であり、さらに任意の $r \in A+B$ に対して $r = a + b$ ($a \in A, b \in B$) となる組 $(a, b)$ は**有限個**しか存在しない。よって積の係数 $\sum_{a+b=r} c_a d_b$ は常に有限和として定まる。
* **体になる理由：** $f \neq 0$ のとき、最小の指数 $q_0 = \min \mathrm{supp}(f)$ で括って $f = c_{q_0} t^{q_0} (1 - g)$（$\mathrm{supp}(g) \subset \mathbb{Q}_{>0}$）と書ける。逆元はノイマン級数 $\sum_{n=0}^{\infty} g^n$ で与えられ、整列性からこれも well-defined となる。

### 定理（ハーン級数体の代数閉性）

$k$ が代数閉体（標数は任意）のとき、ハーン級数体 $k((t^{\mathbb{Q}}))$ は**代数閉体**である。

したがって、$k((t))$ の代数閉包 $\overline{k((t))}$ は、$k((t^{\mathbb{Q}}))$ の部分体として埋め込まれる：


$$k((t)) \subsetneq \bigcup_{n \ge 1} k((t^{1/n})) \subsetneq \overline{k((t))} \subsetneq k((t^{\mathbb{Q}})).$$

---

## 3. 真の代数閉包 $\overline{k((t))}$ の特徴づけ

標数 $0$ のピュイズー級数体とは異なり、$k((t^{\mathbb{Q}}))$ は $\overline{k((t))}$ より**真に大きい**（たとえば $t^{\pi}$ こそ入らないが、$\sum_{n=1}^{\infty} t^{1 - 1/n}$ のような $k((t))$ 上超越的な元を大量に含む）。

では、ハーン級数 $f \in k((t^{\mathbb{Q}}))$ が $k((t))$ 上代数的であるための必要十分条件は何か。

1. **分母の制限（必要条件）：**
$f \in \overline{k((t))}$ ならば、ある $p$ と互いに素な正整数 $N$ が存在して、$\mathrm{supp}(f)$ のすべての元の分母は $N p^m$（$m \ge 0$）の形に限られる。つまり、分母に現れる $p$ 以外の素因数は有界である（順分岐の部分は有限の $N$ で抑えられる）。
2. **ケドラーヤの定理（Kedlaya, 2001）：**
$\overline{k((t))}$ は、$k((t^{\mathbb{Q}}))$ の元のうち、係数の並びが「**twist-recurrent**（捻り漸化式を満たす）」という有限性条件を満たすもの全体として完全に特徴づけられる。
特に $k = \overline{\mathbb{F}_p}$ の場合、これはクリストルの定理（Christol's theorem）の一般化となり、$f \in \overline{\mathbb{F}_p((t))}$ であることと、指数の $p$-進展開を読み込んで係数を出力する有限オートマトンが存在すること（$p$-自動的であること）が同値になる。

---

## 4. 標数 $0$ と正標数の比較まとめ

| 項目 | 標数 $0$（$\mathbb{C}((t))$） | 標数 $p > 0$（$k((t))$） |
| --- | --- | --- |
| **分岐の種類** | 順分岐のみ | 順分岐 ＋ **野生分岐** |
| **ピュイズー級数体** | 代数閉包と**一致** | 代数閉体にならない（反例：$Y^p - Y - t^{-1} = 0$） |
| **代数閉包を含む自然な体** | ピュイズー級数体 $\mathbb{C}\langle\langle t \rangle\rangle$ | ハーン級数体 $k((t^{\mathbb{Q}}))$ |
| **指数の特徴** | 分母が有界、下に有界 | 整列集合、分母は $N p^m$ 型（$p \nmid N$） |
| **絶対ガロア群の構造** | $\widehat{\mathbb{Z}}$（可換で単純） | 極めて複雑（野生惰性群を含む非可換群） |

----------

# A3

ピュイズーの定理をヘンゼルの補題を使わずに証明可能である。Hensel の補題を一切用いず、**Newton 多角形 (Newton polygon)** の考え方に基づいて Puiseux 級数解の項を 1 つずつ直接構成する証明（Newton–Puiseux のアルゴリズム）が存在する。

この方法の核心は、各ステップで得られる多項式の根の重複度が単調非増加であることから、有限ステップ後に重複度が一定になり、それ以降は指数の分母が一切増えないことを示す点にある。

以下、この証明を完全に self-contained に書き下す。

---

## 準備：付値と最低次係数

Puiseux 級数体 $P = \bigcup_{n=1}^{\infty} \mathbb{C}((t^{1/n}))$ の任意の非ゼロ元 $a = \sum_{k=m}^{\infty} c_k t^{k/n}$ （ $c_m \neq 0$ ）に対し、その $t$-進付値を $v(a) := m/n \in \mathbb{Q}$ 、最低次係数を $\mathrm{lc}(a) := c_m \in \mathbb{C}^\times$ と定める。また $v(0) := +\infty$ とする。

任意の $a, b \in P$ に対し、次が成り立つ。

$$v(ab) = v(a) + v(b), \qquad v(a + b) \ge \min\{v(a), v(b)\}$$

さらに、$P$ の部分環 $R := \{a \in P \mid v(a) \ge 0\}$ を考え、写像 $\pi : R \to \mathbb{C}$ を $a$ の定数項（ $t^0$ の係数）を取り出す環準同型とする。すなわち、$v(a) > 0$ ならば $\pi(a) = 0$ 、$v(a) = 0$ ならば $\pi(a) = \mathrm{lc}(a)$ である。多項式 $g(Z) = \sum_{i=0}^{d} b_i Z^i \in R[Z]$ に対し、その係数を $\pi$ で送った多項式を $\bar{g}(Z) := \sum_{i=0}^{d} \pi(b_i) Z^i \in \mathbb{C}[Z]$ と書く。

---

## 定理（Puiseux）の直接証明

$P$ が $\mathbb{C}((t))$ の代数拡大であることは明らかであるから、任意の次数 $d \ge 1$ のモニック多項式 $f(Y) \in P[Y]$ が $P$ 内に根を持つことを示せばよい。

$f(Y)$ の係数は有限個なので、ある正整数 $n_0$ が存在して $f(Y) \in \mathbb{C}((t^{1/n_0}))[Y]$ となる。変数 $s := t^{1/n_0}$ と置き直せば $P = \bigcup_{n=1}^{\infty} \mathbb{C}((s^{1/n}))$ であるから、最初から $f(Y) \in \mathbb{C}((t))[Y]$ として一般性を失わない。

$f_0(Y) := f(Y) = \sum_{i=0}^{d} a_i^{(0)} Y^i$ （ $a_d^{(0)} = 1$ ）とおく。もし $a_0^{(0)} = 0$ ならば $Y = 0$ が根であるから証明は終わる。以下 $a_0^{(0)} \neq 0$ と仮定する。

### ステップ 1：初期項の構成

有理数 $\gamma_1$ を次で定義する。

$$\gamma_1 := \min_{0 \le i < d} \frac{v(a_i^{(0)})}{d - i} \in \mathbb{Q}$$

$a_0^{(0)} \neq 0$ より $v(a_0^{(0)}) < +\infty$ であるから、$\gamma_1$ は有限の有理数として well-defined である。定義より、すべての $0 \le i < d$ に対して $v(a_i^{(0)}) + i \gamma_1 \ge d \gamma_1$ が成り立ち、かつ等号が成り立つ $i < d$ が少なくとも 1 つ存在する。また $i = d$ については $a_d^{(0)} = 1$ より $v(a_d^{(0)}) + d \gamma_1 = d \gamma_1$ である。

そこで、多項式 $g_1(Z) \in P[Z]$ を

$$g_1(Z) := t^{-d \gamma_1} f_0(t^{\gamma_1} Z) = \sum_{i=0}^{d} \left( a_i^{(0)} t^{(i - d)\gamma_1} \right) Z^i$$

と定義する。各係数の付値は $v(a_i^{(0)}) + (i - d)\gamma_1 \ge 0$ であるから $g_1(Z) \in R[Z]$ であり、$\bar{g}_1(Z) \in \mathbb{C}[Z]$ は最高次の項 $Z^d$ と、ある $i < d$ に対する非ゼロの項 $\mathrm{lc}(a_i^{(0)}) Z^i$ を持つ。

もし $\bar{g}_1(Z)$ が $0$ 以外の根を持たないとすると、$\mathbb{C}$ が代数閉体であることから $\bar{g}_1(Z) = Z^d$ となり、$i < d$ の非ゼロ項が存在することに矛盾する。したがって、$\bar{g}_1(Z)$ は非ゼロの根 $c_1 \in \mathbb{C}^\times$ を持つ。その根 $c_1$ の $\bar{g}_1(Z)$ における重複度を $m_1$ とおく。すると $1 \le m_1 \le d$ である。

ここで新たな多項式 $f_1(Y_1) \in R[Y_1]$ を

$$f_1(Y_1) := g_1(c_1 + Y_1) = \sum_{i=0}^{d} a_i^{(1)} Y_1^i$$

と定める。$\bar{f}_1(Y_1) = \bar{g}_1(c_1 + Y_1)$ は $Y_1 = 0$ を重複度 $m_1$ の根に持つため、係数 $a_i^{(1)}$ は次の性質 $(*_1)$ を満たす。

* $0 \le i < m_1$ ならば $v(a_i^{(1)}) > 0$
* $i = m_1$ ならば $v(a_{m_1}^{(1)}) = 0$
* $m_1 < i \le d$ ならば $v(a_i^{(1)}) \ge 0$

### ステップ 2：帰納的な構成

$k \ge 1$ に対し、多項式 $f_k(Y_k) = \sum_{i=0}^{d} a_i^{(k)} Y_k^i \in R[Y_k]$ と正整数 $m_k$ （ $1 \le m_k \le d$ ）が構成されており、次の性質 $(*_k)$ を満たすとする。

* $0 \le i < m_k$ ならば $v(a_i^{(k)}) > 0$
* $i = m_k$ ならば $v(a_{m_k}^{(k)}) = 0$
* $m_k < i \le d$ ならば $v(a_i^{(k)}) \ge 0$

もし $a_0^{(k)} = 0$ ならば、$Y_k = 0$ が $f_k(Y_k) = 0$ の根となる。このとき、変数変換を逆に辿って得られる有限和

$$y := \sum_{j=1}^{k} c_j t^{\gamma_1 + \cdots + \gamma_j} \in P$$

が $f_0(y) = 0$ を満たすため、ここで構成を終了し証明は完了する。

以下、すべての $k \ge 1$ に対して $a_0^{(k)} \neq 0$ であるとする。このとき、有理数 $\gamma_{k+1}$ を次で定義する。

$$\gamma_{k+1} := \min_{0 \le i < m_k} \frac{v(a_i^{(k)})}{m_k - i} \in \mathbb{Q}$$

性質 $(*_k)$ より $0 \le i < m_k$ に対して $v(a_i^{(k)}) > 0$ であり、かつ $a_0^{(k)} \neq 0$ より $v(a_0^{(k)}) < +\infty$ なので、$\gamma_{k+1} > 0$ である。

多項式 $g_{k+1}(Z) \in P[Z]$ を

$$g_{k+1}(Z) := t^{-m_k \gamma_{k+1}} f_k(t^{\gamma_{k+1}} Z) = \sum_{i=0}^{d} \left( a_i^{(k)} t^{(i - m_k)\gamma_{k+1}} \right) Z^i$$

と定義する。各 $i$ に対する係数の付値 $v(a_i^{(k)}) + (i - m_k)\gamma_{k+1}$ を評価する。

* $0 \le i < m_k$ のとき：$\gamma_{k+1}$ の定義より $v(a_i^{(k)}) + (i - m_k)\gamma_{k+1} \ge 0$ であり、等号が成り立つ $i < m_k$ が少なくとも 1 つ存在する。
* $i = m_k$ のとき：$v(a_{m_k}^{(k)}) = 0$ より付値はちょうど $0$ である。
* $m_k < i \le d$ のとき：$v(a_i^{(k)}) \ge 0$ かつ $(i - m_k)\gamma_{k+1} > 0$ より、付値は真に正（ $> 0$ ）である。

したがって $g_{k+1}(Z) \in R[Z]$ であり、$\bar{g}_{k+1}(Z) \in \mathbb{C}[Z]$ は次数ちょうど $m_k$ の多項式であって、ある $i < m_k$ に対する非ゼロの項を持つ。ステップ 1 と同様に、$\bar{g}_{k+1}(Z)$ は非ゼロの根 $c_{k+1} \in \mathbb{C}^\times$ を持つ。その重複度を $m_{k+1}$ とおくと、

$$1 \le m_{k+1} \le \deg \bar{g}_{k+1} = m_k$$

が成り立つ。そこで $f_{k+1}(Y_{k+1}) := g_{k+1}(c_{k+1} + Y_{k+1}) \in R[Y_{k+1}]$ とおけば、$\bar{f}_{k+1}(Y_{k+1}) = \bar{g}_{k+1}(c_{k+1} + Y_{k+1})$ は $Y_{k+1} = 0$ を重複度 $m_{k+1}$ の根に持つため、$f_{k+1}$ は性質 $(*_{k+1})$ を満たす。

### ステップ 3：指数の分母の有界性と級数の構成

ステップ 2 により、正整数の単調非増加列 $d \ge m_1 \ge m_2 \ge m_3 \ge \cdots \ge 1$ が得られる。よって、ある正整数 $K$ が存在して、すべての $k \ge K$ に対して

$$m_k = m_K =: m$$

となる。

このとき、任意の $k \ge K$ に対し、$\bar{g}_{k+1}(Z)$ は次数 $m$ であり、かつ $c_{k+1} \in \mathbb{C}^\times$ を重複度 $m$ の根に持つ。ゆえに、ある $\alpha \in \mathbb{C}^\times$ を用いて

$$\bar{g}_{k+1}(Z) = \alpha (Z - c_{k+1})^m$$

と表される。右辺を展開したときの $Z^{m-1}$ の係数は $-\alpha m c_{k+1}$ である。ここで $\mathrm{char}(\mathbb{C}) = 0$ かつ $m \ge 1$ 、$\alpha, c_{k+1} \neq 0$ であるから、$-\alpha m c_{k+1} \neq 0$ である。

すなわち、$g_{k+1}(Z)$ における $Z^{m-1}$ の係数 $a_{m-1}^{(k)} t^{-\gamma_{k+1}}$ の付値は $0$ でなければならない。したがって、すべての $k \ge K$ に対して

$$\gamma_{k+1} = v(a_{m-1}^{(k)})$$

が成り立つ。

ここで、$f_K(Y_K)$ の係数と $\gamma_1, \dots, \gamma_K$ に現れる分母の公倍数となる正整数 $N$ を 1 つとる。すなわち、$f_K(Y_K) \in \mathbb{C}((t^{1/N}))[Y_K]$ かつ $\gamma_1, \dots, \gamma_K \in \frac{1}{N} \mathbb{Z}$ である。

すると $k = K$ に対して $\gamma_{K+1} = v(a_{m-1}^{(K)}) \in \frac{1}{N} \mathbb{Z}_{ > 0}$ となるから、$t^{\gamma_{K+1}} \in \mathbb{C}((t^{1/N}))$ であり、定義より $f_{K+1}(Y_{K+1}) \in \mathbb{C}((t^{1/N}))[Y_{K+1}]$ となる。帰納法により、すべての $k \ge K$ に対して

$$\gamma_{k+1} \in \frac{1}{N} \mathbb{Z}_{ > 0}, \qquad f_{k+1}(Y_{k+1}) \in \mathbb{C}((t^{1/N}))[Y_{k+1}]$$

が従う。

各 $k \ge 1$ に対して $\epsilon_k := \gamma_1 + \gamma_2 + \cdots + \gamma_k$ とおく。$k \ge 1$ で $\gamma_{k+1} > 0$ より $\epsilon_1 < \epsilon_2 < \epsilon_3 < \cdots$ は狭義単調増加であり、しかも $k \ge K$ で $\epsilon_{k+1} - \epsilon_k = \gamma_{k+1} \ge \frac{1}{N}$ であるから $\lim_{k \to \infty} \epsilon_k = +\infty$ かつすべての $\epsilon_k \in \frac{1}{N}\mathbb{Z}$ である。

したがって、形式的級数

$$y := \sum_{k=1}^{\infty} c_k t^{\epsilon_k}$$

は $\mathbb{C}((t^{1/N})) \subset P$ の元として well-defined である。

### ステップ 4：$f_0(y) = 0$ の検証

各 $k \ge 1$ に対し、$y$ の残余部分 $r_k \in \mathbb{C}((t^{1/N}))$ を

$$r_k := \sum_{j=k+1}^{\infty} c_j t^{\epsilon_j - \epsilon_k}$$

と定める。$\epsilon_{k+1} - \epsilon_k = \gamma_{k+1} > 0$ より $v(r_k) = \gamma_{k+1} > 0$ である。また定義より $y = t^{\gamma_1}(c_1 + r_1)$ および $r_k = t^{\gamma_{k+1}}(c_{k+1} + r_{k+1})$ （ $k \ge 1$ ）が成り立つ。

$f_k$ の定義を繰り返し適用すると、任意の $k \ge 1$ に対して

$$f_0(y) = t^{d \gamma_1} f_1(r_1) = t^{d \gamma_1 + m_1 \gamma_2} f_2(r_2) = \cdots = t^{d \gamma_1 + \sum_{j=2}^{k} m_{j-1} \gamma_j} f_k(r_k)$$

が得られる。$f_k(Y_k) \in R[Y_k]$ かつ $v(r_k) > 0$ より $v(f_k(r_k)) \ge 0$ であるから、

$$v(f_0(y)) \ge d \gamma_1 + \sum_{j=2}^{k} m_{j-1} \gamma_j$$

がすべての $k \ge 1$ に対して成り立つ。$j > K$ に対して $m_{j-1} = m \ge 1$ かつ $\gamma_j \ge \frac{1}{N}$ であるから、右辺は $k \to \infty$ のとき $+\infty$ に発散する。ゆえに $v(f_0(y)) = +\infty$ 、すなわち $f_0(y) = 0$ である。$\square$

---

## 補足：正標数でどこが破綻するか

上の証明において $\mathrm{char}(\mathbb{C}) = 0$ を用いたのは、ステップ 3 の「$(Z - c_{k+1})^m$ の $Z^{m-1}$ の係数 $-m c_{k+1}$ が $0$ でない」という 1 箇所のみである。

標数 $p > 0$ の場合、重複度 $m$ が $p$ の倍数（例えば $m = p$ ）で安定すると、$(Z - c_{k+1})^p = Z^p - c_{k+1}^p$ となって $Z^{p-1}$ の項が消えてしまう。その結果、$\gamma_{k+1} = v(a_{m-1}^{(k)})$ が成立せず、$\gamma_{k+1} = v(a_0^{(k)})/p$ のようにステップごとに分母が $p$ 倍ずつ増え続ける現象（Artin–Schreier 方程式 $Y^p - Y - t^{-1} = 0$ など）が起こり得る。

----------

# A4

ℂ[[t]]係数のモニックな多項式F(x)のt=0のときの解の1つをcとすると、ある正の整数rが存在して、ある α(t)∈c+t^{1/r}ℂ[[t^{1/r}]]が存在する。rはF(x)からどのように求まるのか？

条件を満たす正整数 $r$ のうち**最小のもの**は、代数的には「 $F(x)$ の $\mathbb{C}[[t]][x]$ における既約因子の次数」として完全に特徴づけられ、計算アルゴリズムとしては「 Newton 多角形（Newton polygon）の手続きで現れる分母の積」として $F(x)$ から有限ステップで明示的に求まる。

---

## 1. 最小の $r$ の代数的特徴づけ

$F(x) \in \mathbb{C}[[t]][x]$ を $\mathbb{C}[[t]][x]$ においてモニックな既約多項式の積に分解し、

$$F(x) = P_1(x) P_2(x) \cdots P_s(x)$$

とおく。$\alpha(t) \in c + t^{1/r} \mathbb{C}[[t^{1/r}]]$ が $F(\alpha(t)) = 0$ を満たすならば、ある既約因子 $P_j(x)$ に対して $P_j(\alpha(t)) = 0$ である。

### 命題

$P(x) \in \mathbb{C}[[t]][x]$ をモニックな既約多項式とし、$\alpha(t) \in P = \bigcup_{n=1}^{\infty} \mathbb{C}((t^{1/n}))$ を $P(\alpha(t)) = 0$ の 1 つの根とする。このとき、$\alpha(t) \in \mathbb{C}[[t^{1/r}]]$ となる最小の正整数 $r$ は、$P(x)$ の次数に一致する。

$$r = \deg P = [\mathbb{C}((t))(\alpha(t)) : \mathbb{C}((t))]$$

### 証明

$\mathbb{C}[[t]]$ は一意分解整域であり、$P(x)$ はモニックであるから、Gauss の補題により $P(x)$ は商体 $\mathbb{C}((t))$ 上でも既約である。したがって $\alpha(t)$ の $\mathbb{C}((t))$ 上の最小多項式は $P(x)$ であり、拡大次数は $[\mathbb{C}((t))(\alpha(t)) : \mathbb{C}((t))] = \deg P$ である。

一方、$r$ を $\alpha(t) \in \mathbb{C}((t^{1/r}))$ となる最小の正整数とする。拡大 $\mathbb{C}((t^{1/r})) / \mathbb{C}((t))$ は、$t^{1/r} \mapsto \zeta_r t^{1/r}$ （ $\zeta_r := e^{2\pi i / r}$ ）で生成される巡回群 $\mathbb{Z}/r\mathbb{Z}$ を Galois 群に持つ Galois 拡大である。Galois 理論より、その中間体は $r$ の約数 $d \mid r$ に対応する $\mathbb{C}((t^{1/d}))$ に限られる。

$\mathbb{C}((t))(\alpha(t))$ は $\mathbb{C}((t^{1/r})) / \mathbb{C}((t))$ の中間体であるから、ある $d \mid r$ に対して $\mathbb{C}((t))(\alpha(t)) = \mathbb{C}((t^{1/d}))$ となる。$r$ の最小性より $d = r$ でなければならず、ゆえに

$$\deg P = [\mathbb{C}((t))(\alpha(t)) : \mathbb{C}((t))] = [\mathbb{C}((t^{1/r})) : \mathbb{C}((t))] = r$$

である。$\square$

---

## 2. 上界と即座に判定できるケース

$\bar{F}(x) := F(x) \bmod t \in \mathbb{C}[x]$ における $c$ の重複度を $m$ （ $1 \le m \le \deg F$ ）とする。Hensel の補題により、$F(x) = G(x) H(x)$ （ $\deg G = m$ 、$\bar{G}(x) = (x - c)^m$ 、$\bar{H}(c) \neq 0$ ）と分解される。$c$ に収束する根はすべて $G(x)$ の根であるから、対応する既約因子 $P(x)$ は $G(x)$ を割り切る。したがって次が直ちに従う。

* **最小の $r$ の上界**：任意の根 $\alpha(t) \in c + t^{1/r} \mathbb{C}[[t^{1/r}]]$ に対し、最小の $r$ は $1 \le r \le m$ を満たす。
* **単根の場合（ $m = 1$ ）**：必ず $r = 1$ であり、$\alpha(t) \in c + t \mathbb{C}[[t]]$ となる。
* **共通の $r$ の自明な上界**：$c$ に収束する $F(x)$ のすべての根を同時に収容する $r$ としては、$\mathrm{lcm}(1, 2, \dots, m)$ （あるいは粗く $m!$ ）をとれば常に十分である。

---

## 3. Newton 多角形による $r$ の具体的な計算法

$\mathbb{C}[[t]][x]$ での既約分解を直接行わなくても、Newton 多角形の手続き（Newton–Puiseux のアルゴリズム）を用いることで、$F(x)$ の係数から最小の $r$ を有限ステップで計算できる。

手順は次の通りである。

1. **原点の移動**：$F_0(y) := F(c + y) = \sum_{i=0}^{d} a_i^{(0)}(t) y^i \in \mathbb{C}[[t]][y]$ とおく。$y = 0$ が $F_0(y) = 0$ の根ならば $r = 1$ で終了する。
2. **Newton 多角形の構成**：ステップ $k$ （最初は $k = 0$ 、変数 $u_0 := t$ 、重複度 $m_0 := m$ ）において、多項式 $F_k(y_k) = \sum_{i=0}^{d} a_i^{(k)}(u_k) y_k^i \in \mathbb{C}[[u_k]][y_k]$ に対し、点集合

$$S_k := \{ (i, v_{u_k}(a_i^{(k)})) \mid 0 \le i \le m_k,\ a_i^{(k)} \neq 0 \}$$



の下側凸包（Newton 多角形）をとる。
3. **辺の選択と分母 $q_{k+1}$ の抽出**：下側凸包の辺（負の傾きを持つ線分）を 1 つ選ぶ。その傾きを $-\frac{p_{k+1}}{q_{k+1}}$ （ $p_{k+1}, q_{k+1} \in \mathbb{Z}_{ > 0}$ 、$\gcd(p_{k+1}, q_{k+1}) = 1$ ）とする。
4. **変数変換と特性多項式**：新たな変数 $u_{k+1} := u_k^{1/q_{k+1}}$ を導入し、$y_k = u_{k+1}^{p_{k+1}} Z$ とおいて

$$g_{k+1}(Z) := u_{k+1}^{-e} F_k(u_{k+1}^{p_{k+1}} Z) \in \mathbb{C}[[u_{k+1}]][Z]$$



（ $e$ は係数の最小付値）を作る。$\bar{g}_{k+1}(Z) := g_{k+1}(Z) \bmod u_{k+1} \in \mathbb{C}[Z]$ の非ゼロの根 $c_{k+1} \in \mathbb{C}^\times$ を 1 つ選び、その重複度を $m_{k+1}$ とおく。
5. **終了判定**：
* $m_{k+1} = 1$ （単根）ならば、Hensel の補題によりそれ以降の高次項はすべて $u_{k+1}$ の整数べきで決まるため、**ここで分母の増加は終了する**。
* $m_{k+1} > 1$ ならば、$F_{k+1}(y_{k+1}) := g_{k+1}(c_{k+1} + y_{k+1})$ とおいてステップ 2 に戻る。



この手続きは（ $F(x)$ が無平方であれば）必ず有限回 $s$ ステップで $m_s = 1$ に到達して終了する。そして、各ステップで現れた既約分数の分母 $q_1, q_2, \dots, q_s$ の積が、選んだ分枝に対する**最小の $r$** に一致する。

$$r = q_1 q_2 \cdots q_s$$

（ $F(x)$ に重根がある場合は、あらかじめ $F_{\mathrm{red}}(x) := F(x) / \gcd(F(x), F'(x))$ に置き換えてから同じ手続きを行えば、必ず $m_s = 1$ で停止する。）

---

## 4. 具体例

モニック多項式

$$F(x) = x^4 - 2 t x^2 - 4 t^2 x + t^2 - t^3 \in \mathbb{C}[[t]][x]$$

を考える。$t = 0$ のとき $\bar{F}(x) = x^4$ であるから、$c = 0$ であり重複度は $m = 4$ である。

1. **第 1 ステップ（ $u_0 = t$ ）**：
非ゼロ係数の点は $(4, 0),\ (2, 1),\ (1, 2),\ (0, 2)$ である。これらの下側凸包は $(4, 0)$ と $(0, 2)$ を結ぶ 1 本の辺（途中に $(2, 1)$ を含む）からなり、傾きは $-\frac{1}{2}$ である。よって $p_1 = 1,\ q_1 = 2$ を得る。
$u_1 := t^{1/2}$ 、$x = u_1 Z$ とおくと、

$$g_1(Z) := u_1^{-4} F(u_1 Z) = Z^4 - 2 Z^2 + 1 - 4 u_1 Z - u_1^2 = (Z^2 - 1)^2 - u_1 (4Z + u_1)$$



となる。$\bar{g}_1(Z) = (Z - 1)^2 (Z + 1)^2$ であるから、根 $c_1 = 1$ を選ぶと重複度は $m_1 = 2 > 1$ である。
2. **第 2 ステップ（ $u_1 = t^{1/2}$ ）**：
$Z = 1 + y_1$ とおくと、

$$F_1(y_1) := g_1(1 + y_1) = (2 y_1 + y_1^2)^2 - u_1 (4 + 4 y_1 + u_1) = y_1^4 + 4 y_1^3 + 4 y_1^2 - 4 u_1 y_1 - (4 u_1 + u_1^2)$$



となる。$0 \le i \le m_1 = 2$ に対する点は $(2, 0),\ (1, 1),\ (0, 1)$ であり、下側凸包は $(2, 0)$ と $(0, 1)$ を結ぶ 1 本の辺からなる。傾きは $-\frac{1}{2}$ であるから、$p_2 = 1,\ q_2 = 2$ を得る。
$u_2 := u_1^{1/2} = t^{1/4}$ 、$y_1 = u_2 W$ とおくと、

$$g_2(W) := u_2^{-2} F_1(u_2 W) = 4 W^2 - 4 + O(u_2)$$



となる。$\bar{g}_2(W) = 4(W - 1)(W + 1)$ の根 $c_2 = \pm 1$ はともに重複度 $m_2 = 1$ （単根）であるから、ここで手続きは終了する。

以上より、求める最小の正整数 $r$ は

$$r = q_1 q_2 = 2 \cdot 2 = 4$$

と求まる。実際、この方程式の根は $\alpha(t) = t^{1/2} + t^{3/4} \in t^{1/4} \mathbb{C}[[t^{1/4}]]$ （およびその共役）であり、$F(x)$ は $\mathbb{C}[[t]][x]$ 上で既約（次数 $4$ ）である。

----------

# A5

3 つの質問それぞれについて、完全に self-contained な形で解説・証明する。

---

## 1. $r$ を先に求めて未定係数法で $c_i$ を決めることで示せるか

**示せる。** ただし、$r$ の値だけを先に知って $\alpha(t) = c + \sum_{k=1}^{\infty} c_k t^{k/r}$ と代入しただけでは、初期の係数 $c_1, c_2, \dots$ を決める方程式が非線形（多項式方程式）になり、分岐の選択が生じる。

したがって、正確には「 Newton 多角形の手続きによって **$r$ と、分岐が完全に分離するまでの有限個の初期係数 $c_1, \dots, c_N$** を先に決定し、残りのすべての係数 $c_k$ （ $k > N$ ）を未定係数法（ 1 次方程式の逐次解法）で一意に構成する」という手順をとることで、存在を厳密に示すことができる。

### 命題（未定係数法による構成）

$F(x) \in \mathbb{C}[[t]][x]$ を無平方（ $\gcd(F, F') = 1$ ）なモニック多項式とする（重根がある場合は $F / \gcd(F, F')$ に置き換えておく）。Newton 多角形の手続きを $m_s = 1$ （単根）になるまで $s$ ステップ実行して得られた最小の分母を $r := q_1 \cdots q_s$ 、変数 $u := t^{1/r}$ とし、そこまでの変数変換で得られた初期多項式を

$$P_0(u) := c + c_1 u + \cdots + c_N u^N \in \mathbb{C}[u]$$

とおく。このとき、ある非負整数 $L$ と非ゼロ定数 $A \in \mathbb{C}^\times$ が存在して、形式的べき級数 $\alpha(u) = P_0(u) + \sum_{k=N+1}^{\infty} c_k u^k$ を $F(\alpha(u)) = 0$ に代入して $u^{k + L}$ の係数を比較すると、すべての $k > N$ に対して

$$A c_k + \Phi_k(c_{N+1}, \dots, c_{k-1}) = 0$$

の形（ $\Phi_k$ は $c_{N+1}, \dots, c_{k-1}$ の多項式）の **1 次方程式** が得られる。ゆえに $c_{N+1}, c_{N+2}, \dots$ は順に一意に定まり、$F(\alpha(u)) = 0$ を満たす $\alpha(u) \in c + u \mathbb{C}[[u]]$ が存在する。

### 証明

$m_s = 1$ に到達した段階で、多項式 $F$ は $x = P_0(u) + u^{N+1} w$ という変数変換によって、ある整数 $E \ge 0$ を用いて

$$G(u, w) := u^{-E} F(P_0(u) + u^{N+1} w) \in \mathbb{C}[[u]][w]$$

と表され、かつ $G(0, 0) = 0$ および $A := \frac{\partial G}{\partial w}(0, 0) \in \mathbb{C}^\times$ を満たす（これが単根 $m_s = 1$ の意味である）。

ここで $w(u) = \sum_{j=0}^{\infty} d_j u^j$ （ $d_j := c_{N+1+j}$ ）とおき、$G(u, w)$ を $w$ について展開して

$$G(u, w) = a_0(u) + a_1(u) w + \sum_{m=2}^{d} a_m(u) w^m \qquad (a_m(u) \in \mathbb{C}[[u]])$$

と書く。条件より $a_0(0) = 0$ 、$a_1(0) = A \neq 0$ である。

$G(u, w(u)) = 0$ における $u^0$ の係数を比較すると、$a_0(0) + A d_0 = 0$ より $d_0 = 0$ が定まる（実際、$w(u)$ の定数項は $0$ にとれる）。次に、$j \ge 1$ に対して $u^j$ の係数を比較する。

* $a_1(u) w(u)$ における $u^j$ の係数は $A d_j + (\text{高々 } d_0, \dots, d_{j-1} \text{ の線形結合})$ である。
* $m \ge 2$ に対し、$d_0 = 0$ より $w(u) \in u \mathbb{C}[[u]]$ であるから、$w(u)^m$ の $u^j$ の係数には $d_j$ は一切現れず、$d_1, \dots, d_{j-1}$ の多項式のみが現れる。

したがって、すべての $j \ge 1$ に対して $u^j$ の係数が $0$ であるという条件は

$$A d_j + \Psi_j(d_1, \dots, d_{j-1}) = 0$$

と同値になる。$A \neq 0$ であるから、$d_j = -A^{-1} \Psi_j(d_1, \dots, d_{j-1})$ によりすべての係数 $d_j = c_{N+1+j}$ が帰納的に一意に定まり、$G(u, w(u)) = 0$ 、すなわち $F(\alpha(u)) = 0$ を満たす。$\square$

---

## 2. 係数 $c_k$ の明示公式（Lagrange–Bürmann の反転公式）

係数を逐次計算ではなく**閉じた明示公式**で表すこともできる。基本となるのは **Lagrange–Bürmann の反転公式（形式的留数公式）** である。

### 単根（ $m = 1,\ r = 1$ ）の場合の明示公式

$F(t, x) \in \mathbb{C}[[t]][x]$ が $F(0, c) = 0$ かつ $F_x(0, c) \neq 0$ を満たすとする。$F(t, x)$ を

$$F(t, x) = F_0(x) + H(t, x), \qquad F_0(x) := F(0, x) \in \mathbb{C}[x], \qquad H(t, x) \in t \mathbb{C}[[t]][x]$$

と分解する。このとき、$F(t, \alpha(t)) = 0$ を満たす唯一の解 $\alpha(t) \in c + t \mathbb{C}[[t]]$ は、$x = c$ における形式的留数 $\mathrm{Res}_{x=c}$ を用いて次で明示的に与えられる。

$$\alpha(t) = c + \sum_{n=1}^{\infty} \frac{(-1)^n}{n} \, \mathrm{Res}_{x=c} \left( \left( \frac{H(t, x)}{F_0(x)} \right)^n dx \right)$$

ここで $H(t, x) \in t \mathbb{C}[[t]][x]$ より、$\left( \frac{H(t, x)}{F_0(x)} \right)^n$ の $t$ に関する最低次数は $n$ 以上であるから、$t^k$ の係数 $c_k$ を求めるには $1 \le n \le k$ の有限和をとるだけでよい。

$$c_k = \sum_{n=1}^{k} \frac{(-1)^n}{n} \, [t^k] \, \mathrm{Res}_{x=c} \left( \left( \frac{H(t, x)}{F_0(x)} \right)^n dx \right)$$

（ $[t^k]$ は $t^k$ の係数を取り出す記号であり、$\mathrm{Res}_{x=c}(f(x) dx)$ は $f(x)$ を $x - c$ で Laurent 展開したときの $(x - c)^{-1}$ の係数である。）

### 公式の導出（証明）

Hensel の補題により $F(t, x) = (x - \alpha(t)) Q(t, x)$ （ $Q(t, x) \in \mathbb{C}[[t]][x]$ 、$Q(0, c) \neq 0$ ）と分解される。両辺の $x$ に関する対数微分をとると

$$\frac{F_x(t, x)}{F(t, x)} = \frac{1}{x - \alpha(t)} + \frac{Q_x(t, x)}{Q(t, x)}$$

である。$\alpha(t) - c \in t \mathbb{C}[[t]]$ であるから、$\mathbb{C}((x - c))[[t]]$ において

$$\frac{1}{x - \alpha(t)} = \frac{1}{(x - c) - (\alpha(t) - c)} = \sum_{j=0}^{\infty} \frac{(\alpha(t) - c)^j}{(x - c)^{j+1}}$$

と展開される。また $Q(0, c) \neq 0$ より $Q_x / Q \in \mathbb{C}[[x - c]][[t]]$ であるため留数は $0$ である。よって $x$ を掛けて留数をとると、

$$\mathrm{Res}_{x=c} \left( \frac{x F_x(t, x)}{F(t, x)} \, dx \right) = \mathrm{Res}_{x=c} \left( \left( c + (x - c) \right) \sum_{j=0}^{\infty} \frac{(\alpha(t) - c)^j}{(x - c)^{j+1}} \, dx \right) = c + (\alpha(t) - c) = \alpha(t)$$

を得る。一方、$F(t, x) = F_0(x) \left( 1 + \frac{H(t, x)}{F_0(x)} \right)$ より、

$$\frac{F_x(t, x)}{F(t, x)} = \frac{F_0'(x)}{F_0(x)} + \frac{\partial}{\partial x} \log \left( 1 + \frac{H(t, x)}{F_0(x)} \right) = \frac{F_0'(x)}{F_0(x)} + \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n} \frac{\partial}{\partial x} \left( \frac{H(t, x)}{F_0(x)} \right)^n$$

である。任意の形式的 Laurent 級数 $g(x)$ に対して $\mathrm{Res}_{x=c}(g'(x) dx) = 0$ であるから、積の微分法則 $(x g)' = g + x g'$ より $\mathrm{Res}_{x=c}(x g'(x) dx) = -\mathrm{Res}_{x=c}(g(x) dx)$ が成り立つ。また $\mathrm{Res}_{x=c} \left( \frac{x F_0'(x)}{F_0(x)} dx \right) = c$ であるから、

$$\alpha(t) = c - \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n} \, \mathrm{Res}_{x=c} \left( \left( \frac{H(t, x)}{F_0(x)} \right)^n dx \right) = c + \sum_{n=1}^{\infty} \frac{(-1)^n}{n} \, \mathrm{Res}_{x=c} \left( \left( \frac{H(t, x)}{F_0(x)} \right)^n dx \right)$$

が得られる。$\square$

### 一般の重根（ $m > 1$ ）の場合

$m > 1$ の場合も、第 1 節のように Newton 多角形の手続きで $m_s = 1$ となる多項式 $G(u, w) \in \mathbb{C}[[u]][w]$ （ $G(0, 0) = 0,\ G_w(0, 0) \neq 0$ ）まで帰着させれば、上の明示公式をそのまま $G(u, w)$ に適用することで、すべての係数 $c_k$ （ $k > N$ ）の閉じた公式が得られる。

---

## 3. 複素関数版（収束 Puiseux の定理）の複素解析による証明

係数が収束べき級数環 $\mathbb{C}\{t\}$ に属する場合には、Hensel の補題も Newton 多角形も使わずに、**正則陰関数定理・被覆空間の理論・Riemann の除去可能特異点定理**のみを用いた極めて簡潔な複素解析的証明が可能である。

### 定理（収束 Puiseux の定理）

$F(t, x) = x^d + a_{d-1}(t) x^{d-1} + \cdots + a_0(t) \in \mathbb{C}\{t\}[x]$ を、原点 $t = 0$ の近傍で正則な係数を持つモニック多項式とし、$F(0, c) = 0$ とする。このとき、ある正整数 $r$ 、ある正数 $\epsilon > 0$ 、および円板 $D_\epsilon := \{ u \in \mathbb{C} \mid \vert{}u\vert{} < \epsilon \}$ 上の正則関数 $\tilde{\alpha}(u) = c + \sum_{k=1}^{\infty} c_k u^k$ が存在して、すべての $u \in D_\epsilon$ に対して

$$F(u^r, \tilde{\alpha}(u)) = 0$$

を満たす。

### 証明

#### ステップ 1：無平方化と穴あき円板上の被覆空間

$\mathbb{C}\{t\}$ の商体 $\mathcal{M}_0$ 上で $F(t, x)$ と $F_x(t, x)$ の最大公約多項式 $D(t, x)$ をとり、$F_{\mathrm{red}}(t, x) := F(t, x) / D(t, x)$ とおく。Gauss の補題により $F_{\mathrm{red}}(t, x) \in \mathbb{C}\{t\}[x]$ は無平方モニック多項式であり、$F_{\mathrm{red}}(0, c) = 0$ を満たす。よって最初から $F(t, x)$ は無平方であると仮定して一般性を失わない。

$F(t, x)$ は無平方であるから、その判別式 $\Delta(t) \in \mathbb{C}\{t\}$ は恒等的に $0$ ではない。正則関数の零点の孤立性より、十分小さな $\delta > 0$ をとれば、円板 $D_\delta := \{ t \in \mathbb{C} \mid \vert{}t\vert{} < \delta \}$ 上ですべての係数 $a_i(t)$ が正則かつ有界であり、穴あき円板

$$D_\delta^* := \{ t \in \mathbb{C} \mid 0 < \vert{}t\vert{} < \delta \}$$

上で $\Delta(t) \neq 0$ が成り立つ。

$X := \{ (t, x) \in D_\delta^* \times \mathbb{C} \mid F(t, x) = 0 \}$ とおき、第 1 成分への射影 $\pi : X \to D_\delta^*$ を考える。任意の $t_0 \in D_\delta^*$ に対し、$\Delta(t_0) \neq 0$ より $F(t_0, x) = 0$ は相異なる $d$ 個の根 $x_1, \dots, x_d \in \mathbb{C}$ を持ち、各 $j$ に対して $F_x(t_0, x_j) \neq 0$ である。

正則陰関数定理により、$t_0$ の十分小さな開近傍 $U \subset D_\delta^*$ と、互いに交わらない $d$ 個の正則関数 $\phi_1, \dots, \phi_d : U \to \mathbb{C}$ が存在して、$\pi^{-1}(U) = \bigsqcup_{j=1}^{d} \{ (t, \phi_j(t)) \mid t \in U \}$ となる。すなわち、$\pi : X \to D_\delta^*$ は $d$ 葉の不分岐被覆写像（unramified covering map）である。

#### ステップ 2：連結成分とべき乗写像による一価化

$X$ を連結成分に分解し、$X = X_1 \sqcup X_2 \sqcup \cdots \sqcup X_s$ とおく。各 $\pi_j := \pi\vert{}_{X_j} : X_j \to D_\delta^*$ は有限葉の連結被覆空間である。その葉数を $r_j \ge 1$ とおく（ $\sum_{j=1}^{s} r_j = d$ ）。

$D_\delta^*$ の基本群は $\pi_1(D_\delta^*, t_0) \cong \mathbb{Z}$ であり、基点 $t_0 \in D_\delta^*$ から原点の周りを反時計回りに 1 周するループ $\gamma$ で生成される。連結被覆空間の理論より、$\pi_{j*}(\pi_1(X_j)) \subset \pi_1(D_\delta^*, t_0) \cong \mathbb{Z}$ は指数 $r_j$ の部分群、すなわち $r_j \mathbb{Z}$ に一致する。

ここで、正数 $\epsilon := \delta^{1/r_j}$ とし、穴あき円板 $D_\epsilon^* := \{ u \in \mathbb{C} \mid 0 < \vert{}u\vert{} < \epsilon \}$ からのべき乗写像

$$p_j : D_\epsilon^* \to D_\delta^*, \qquad p_j(u) := u^{r_j}$$

を考える。$p_{j*}(\pi_1(D_\epsilon^*)) = r_j \mathbb{Z} = \pi_{j*}(\pi_1(X_j))$ であるから、被覆空間の持ち上げ定理（lifting theorem）により、連続写像（したがって正則写像）$\tilde{p}_j : D_\epsilon^* \to X_j$ が存在して $\pi_j \circ \tilde{p}_j = p_j$ を満たす。

$\tilde{p}_j(u) = (u^{r_j}, \tilde{\alpha}_j(u))$ と書けば、$\tilde{\alpha}_j : D_\epsilon^* \to \mathbb{C}$ は $D_\epsilon^*$ 上の**一価正則関数**であり、すべての $u \in D_\epsilon^*$ に対して

$$F(u^{r_j}, \tilde{\alpha}_j(u)) = 0$$

を満たす。さらに、$\zeta_{r_j} := e^{2\pi i / r_j}$ とおくと、各 $u \in D_\epsilon^*$ に対して $r_j$ 個の値 $\tilde{\alpha}_j(\zeta_{r_j}^k u)$ （ $k = 0, 1, \dots, r_j - 1$ ）は $\pi_j^{-1}(u^{r_j})$ の相異なる $r_j$ 個の点を与える。

#### ステップ 3：Riemann の除去可能特異点定理による原点への拡張

係数 $a_i(t)$ は $D_\delta$ 上で有界であるから、ある定数 $M > 0$ が存在して、すべての $t \in D_\delta$ と $0 \le i \le d - 1$ に対して $\vert{}a_i(t)\vert{} \le M$ である。モニック多項式の根の評価（Cauchy の上界）より、$F(t, x) = 0$ を満たす任意の $(t, x)$ に対して $\vert{}x\vert{} \le 1 + M$ が成り立つ。

したがって、正則関数 $\tilde{\alpha}_j : D_\epsilon^* \to \mathbb{C}$ は $D_\epsilon^*$ 上で有界である（ $\vert{}\tilde{\alpha}_j(u)\vert{} \le 1 + M$ ）。**Riemann の除去可能特異点定理**により、$\tilde{\alpha}_j(u)$ は $u = 0$ まで正則に拡張され、$D_\epsilon$ 上の収束べき級数

$$\tilde{\alpha}_j(u) = \sum_{k=0}^{\infty} c_{j, k} u^k$$

として表される。

#### ステップ 4：$c$ に収束する分枝の存在

すべての連結成分 $j = 1, \dots, s$ について得られる $d = \sum_{j=1}^{s} r_j$ 個の根を合わせると、任意の $t \in D_\delta^*$ （ $u_j$ を $u_j^{r_j} = t$ となる 1 つの元とする）に対して

$$F(t, x) = \prod_{j=1}^{s} \prod_{k=0}^{r_j - 1} \left( x - \tilde{\alpha}_j(\zeta_{r_j}^k u_j) \right)$$

が成り立つ。$t \to 0$ （すなわち $u_j \to 0$ ）の極限をとると、$\tilde{\alpha}_j(\zeta_{r_j}^k u_j) \to c_{j, 0}$ であるから、

$$F(0, x) = \prod_{j=1}^{s} (x - c_{j, 0})^{r_j}$$

を得る。仮定より $F(0, c) = 0$ であるから、ある $j \in \{1, \dots, s\}$ が存在して $c_{j, 0} = c$ となる。この $j$ に対して $r := r_j$ 、$\tilde{\alpha}(u) := \tilde{\alpha}_j(u)$ とおけば、求める正則関数 $\tilde{\alpha}(u) = c + \sum_{k=1}^{\infty} c_{j, k} u^k$ が得られる。$\square$

---

### 補足：形式的 Puiseux の定理との対比

この複素解析的証明は、収束べき級数 $\mathbb{C}\{t\}$ に対して「解が収束する（正の収束半径を持つ）」ことまで一挙に証明できるという強力な利点がある。一方で、係数が発散する形式的べき級数 $\mathbb{C}[[t]]$ に対しては穴あき円板 $D_\delta^*$ 上の解析接続が定義できないため、先の Hensel の補題・Newton 多角形・$t$-進 Newton 法といった代数的・位相的手法が必要となる。


