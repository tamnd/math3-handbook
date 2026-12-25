---
title: Phép liên hợp
source: content/F6-category-theory/06-adjunctions/02-adj-definition.md
source_hash: "07df01ee"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa phép liên hợp theo ba cách: bằng một song ánh tự nhiên giữa các tập hom, bằng một đơn vị và một đối đơn vị, và bằng các mũi tên phổ dụng. Ba định nghĩa cho cùng một khái niệm, và mỗi định nghĩa dễ dùng hơn trong một số ví dụ.

## Song ánh tự nhiên giữa các tập hom

Song ánh của @prop:adj-free-group có hai hàm tử, mỗi hàm tử đi theo một chiều, và một song ánh giữa các tập hom tự nhiên theo cả hai phía. Sau đây là dạng tổng quát.

::: definition def:adj-adjunction (Phép liên hợp)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù nhỏ địa phương, và cho $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{C}$ là các hàm tử. Một **phép liên hợp** giữa $F$ và $G$ là một họ song ánh
$$ \varphi_{X, Y} \colon \mathcal{D}(F(X), Y) \to \mathcal{C}(X, G(Y)) , $$
mỗi song ánh ứng với một vật $X$ của $\mathcal{C}$ và một vật $Y$ của $\mathcal{D}$, tự nhiên theo $X$ và $Y$: với mọi cấu xạ $u \colon X' \to X$ trong $\mathcal{C}$, $h \colon F(X) \to Y$ và $k \colon Y \to Y'$ trong $\mathcal{D}$,
$$ \varphi_{X', Y'}(k \circ h \circ F(u)) = G(k) \circ \varphi_{X, Y}(h) \circ u . $$ {#eq:adj-natural}
Khi đó $F$ là một **liên hợp trái** của $G$, và $G$ là một **liên hợp phải** của $F$. Ta viết $F \dashv G$.
:::

::: lean def:adj-adjunction
:::

Cấu xạ $\varphi(h) \colon X \to G(Y)$ là chuyển vị của $h \colon F(X) \to Y$, và $\varphi^{-1}(f)$ là chuyển vị của $f$. Ta thường bỏ các chỉ số của $\varphi$. Liên hợp trái $F$ là hàm tử xuất hiện ở bên trái của một tập hom, ở vị trí thứ nhất, và liên hợp phải $G$ xuất hiện ở vị trí thứ hai.

Phương trình @eq:adj-natural đúng với $u = 1_X$ hoặc với $k = 1_Y$, và hai trường hợp này suy ra trường hợp tổng quát. Vậy $\varphi$ tự nhiên theo $X$ và theo $Y$ một cách riêng rẽ theo nghĩa của Chương 2: hai hàm tử $\mathcal{D}(F(-), -)$ và $\mathcal{C}(-, G(-))$ từ $\mathcal{C}^{\mathrm{op}} \times \mathcal{D}$ đến $\mathsf{Set}$ đẳng cấu tự nhiên. Song ánh ngược cũng tự nhiên: áp dụng $\varphi^{-1}$ cho cả hai vế của @eq:adj-natural cho
$$ \varphi^{-1}(G(k) \circ f \circ u) = k \circ \varphi^{-1}(f) \circ F(u) $$ {#eq:adj-natural-inverse}
với mỗi $f \colon X \to G(Y)$.

Ta đã có sẵn ba ví dụ.

1. Hàm tử nhóm tự do là liên hợp trái của hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$, theo @prop:adj-free-group.
2. Hàm tử môđun tự do $S \mapsto R^{(S)}$ là liên hợp trái của $U \colon \mathsf{Mod}_R \to \mathsf{Set}$, và $S \mapsto \mathbb{Z}[S]$ là liên hợp trái của $U \colon \mathsf{CRing} \to \mathsf{Set}$, theo @ex:adj-free-three.
3. Hàm tử vị nhóm tự do $S \mapsto S^\ast$ là liên hợp trái của $U \colon \mathsf{Mon} \to \mathsf{Set}$.

@fig:adj-hom-sets cho thấy song ánh của ví dụ thứ ba với $S = \{a, b\}$ và vị nhóm $\mathbb{Z}/2$ với phép cộng. Một đồng cấu được xác định bởi các giá trị của nó trên $a$ và $b$. Bốn cặp giá trị cho bốn đồng cấu: ánh xạ không, số chữ cái $a$ theo môđulô $2$, số chữ cái $b$ theo môđulô $2$, và độ dài theo môđulô $2$.

::: figure fig:adj-hom-sets {fig=f6-adj-hom-sets width=0.85}
Song ánh tự nhiên giữa các tập hom của phép liên hợp vị nhóm tự do, vẽ thành hai cột mũi tên. Bên trái: bốn đồng cấu vị nhóm từ vị nhóm tự do trên $S = \{a, b\}$ đến vị nhóm $\mathbb{Z}/2$ với phép cộng, trong đó $|w|_a$ là số chữ cái $a$ trong từ $w$. Bên phải: bốn ánh xạ từ $S$ đến $U(\mathbb{Z}/2)$. Song ánh gửi một đồng cấu $h$ đến thu hẹp của nó lên các chữ cái, tức là ánh xạ $U(h) \circ \eta_S$. Chương trình liệt kê mọi ánh xạ từ các từ có độ dài nhiều nhất $3$ đến $\mathbb{Z}/2$, và giữ lại những ánh xạ gửi từ rỗng đến $0$ và gửi một phép ghép nối $uv$ đến $h(u) + h(v)$. Nó kiểm tra rằng còn lại đúng bốn ánh xạ, rằng đó là bốn ánh xạ của cột bên trái, và rằng phép thu hẹp là một song ánh lên các ánh xạ $S \to \mathbb{Z}/2$.
:::

## Đơn vị và đối đơn vị

Song ánh $\varphi$ gửi các cấu xạ đồng nhất đến hai họ cấu xạ đặc biệt. Với mỗi $X$, cấu xạ đồng nhất của $F(X)$ là một cấu xạ $F(X) \to F(X)$, và chuyển vị của nó là một cấu xạ $X \to G(F(X))$. Với mỗi $Y$, cấu xạ đồng nhất của $G(Y)$ là một cấu xạ $G(Y) \to G(Y)$, và chuyển vị của nó là một cấu xạ $F(G(Y)) \to Y$.

::: definition def:adj-unit-counit (Đơn vị và đối đơn vị)
Cho $\varphi$ là một phép liên hợp $F \dashv G$. **Đơn vị của phép liên hợp** là họ
$$ \eta_X = \varphi_{X, F(X)}(1_{F(X)}) \colon X \to G(F(X)) , $$
và **đối đơn vị của phép liên hợp** là họ
$$ \varepsilon_Y = \varphi^{-1}_{G(Y), Y}(1_{G(Y)}) \colon F(G(Y)) \to Y . $$
**Các đẳng thức tam giác** là hai phương trình
$$ \varepsilon_{F(X)} \circ F(\eta_X) = 1_{F(X)} , \qquad G(\varepsilon_Y) \circ \eta_{G(Y)} = 1_{G(Y)} , $$
với mọi vật $X$ của $\mathcal{C}$ và $Y$ của $\mathcal{D}$.
:::

::: lean def:adj-unit-counit
:::

Với nhóm tự do, $\eta_S \colon S \to U(F(S))$ là phép nhúng các chữ cái, như trong @sec:adj-free. Đối đơn vị $\varepsilon_G \colon F(U(G)) \to G$ là đồng cấu có thu hẹp lên các chữ cái là ánh xạ đồng nhất của $U(G)$. Các chữ cái của $F(U(G))$ là các phần tử của $G$, nên $\varepsilon_G$ gửi một từ $g_1^{\pm 1} \cdots g_n^{\pm 1}$ đến tích $g_1^{\pm 1} \cdots g_n^{\pm 1}$ tính trong $G$. Nó tính giá trị các từ. Với môđun tự do, $\varepsilon_N \colon R^{(N)} \to N$ gửi một tổ hợp hình thức $\sum r_n e_n$ đến phần tử $\sum r_n n$ của $N$. Với vị nhóm tự do, $\varepsilon_M$ nhân ra một từ gồm các phần tử của $M$.

Định lý tiếp theo là công cụ chính của chương. Nó chỉ ra rằng đơn vị và đối đơn vị xác định phép liên hợp, và rằng hai phép biến đổi tự nhiên bất kỳ thỏa các đẳng thức tam giác đều đến từ một phép liên hợp.

::: theorem thm:adj-unit-counit (Phép liên hợp qua đơn vị và đối đơn vị)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{C}$ là các hàm tử.

1. Cho $\varphi$ là một phép liên hợp $F \dashv G$, với đơn vị $\eta$ và đối đơn vị $\varepsilon$. Khi đó $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ là các phép biến đổi tự nhiên, các đẳng thức tam giác đúng, và
$$ \varphi(h) = G(h) \circ \eta_X , \qquad \varphi^{-1}(f) = \varepsilon_Y \circ F(f) $$ {#eq:adj-transpose}
với mọi $h \colon F(X) \to Y$ và $f \colon X \to G(Y)$.
2. Ngược lại, cho $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ là các phép biến đổi tự nhiên thỏa các đẳng thức tam giác. Khi đó các ánh xạ $\varphi(h) = G(h) \circ \eta_X$ tạo thành một phép liên hợp $F \dashv G$, với đơn vị $\eta$ và đối đơn vị $\varepsilon$.
:::

::: proof
1. Đặt $u = 1_X$ và $h = 1_{F(X)}$ trong @eq:adj-natural, và đổi tên $k$ thành $h$: ta được $\varphi(h) = G(h) \circ \varphi(1_{F(X)}) = G(h) \circ \eta_X$. Tương tự, @eq:adj-natural-inverse với $k = 1_Y$, với $1_{G(Y)}$ ở vị trí của $f$ và với $f \colon X \to G(Y)$ ở vị trí của $u$, cho $\varphi^{-1}(f) = \varepsilon_Y \circ F(f)$.

Về tính tự nhiên của $\eta$, cho $u \colon X \to X'$. Theo @eq:adj-transpose với $h = F(u)$, $\varphi(F(u)) = G(F(u)) \circ \eta_X$. Theo @eq:adj-natural với $h = 1_{F(X')}$, $\varphi(1_{F(X')} \circ F(u)) = \eta_{X'} \circ u$. Vậy $G(F(u)) \circ \eta_X = \eta_{X'} \circ u$. Tính tự nhiên của $\varepsilon$ suy ra theo cùng cách từ công thức thứ hai: cả $k \circ \varepsilon_Y$ và $\varepsilon_{Y'} \circ F(G(k))$ đều bằng $\varphi^{-1}(G(k))$ với $k \colon Y \to Y'$.

Về các đẳng thức tam giác, áp dụng các công thức cho các cấu xạ đồng nhất:
$$ 1_{F(X)} = \varphi^{-1}(\eta_X) = \varepsilon_{F(X)} \circ F(\eta_X) , \qquad 1_{G(Y)} = \varphi(\varepsilon_Y) = G(\varepsilon_Y) \circ \eta_{G(Y)} . $$

2. Đặt $\psi(f) = \varepsilon_Y \circ F(f)$ với $f \colon X \to G(Y)$. Với $h \colon F(X) \to Y$, tính tự nhiên của $\varepsilon$ và đẳng thức tam giác thứ nhất cho
$$ \psi(\varphi(h)) = \varepsilon_Y \circ F(G(h)) \circ F(\eta_X) = h \circ \varepsilon_{F(X)} \circ F(\eta_X) = h . $$
Với $f \colon X \to G(Y)$, tính tự nhiên của $\eta$ và đẳng thức tam giác thứ hai cho
$$ \varphi(\psi(f)) = G(\varepsilon_Y) \circ G(F(f)) \circ \eta_X = G(\varepsilon_Y) \circ \eta_{G(Y)} \circ f = f . $$
Vậy $\varphi$ và $\psi$ là các song ánh ngược của nhau. Về @eq:adj-natural, cho $u \colon X' \to X$ và $k \colon Y \to Y'$. Theo tính tự nhiên của $\eta$,
$$ \varphi(k \circ h \circ F(u)) = G(k) \circ G(h) \circ G(F(u)) \circ \eta_{X'} = G(k) \circ G(h) \circ \eta_X \circ u = G(k) \circ \varphi(h) \circ u . $$
Cuối cùng $\varphi(1_{F(X)}) = \eta_X$ và $\psi(1_{G(Y)}) = \varepsilon_Y$, nên đơn vị và đối đơn vị của $\varphi$ là $\eta$ và $\varepsilon$.
:::

::: lean thm:adj-unit-counit
:::

Vậy một phép liên hợp là một bộ bốn $(F, G, \eta, \varepsilon)$ với các đẳng thức tam giác, và ta có thể kiểm tra một phép liên hợp mà không cần viết ra song ánh nào. @fig:adj-triangles vẽ hai đẳng thức này. Với vị nhóm tự do trên một tập $X$, cấu xạ $F(\eta_X)$ biến một từ $x_1 \cdots x_n$ thành từ $(x_1) \cdots (x_n)$ gồm các từ một chữ cái, và $\varepsilon_{F(X)}$ ghép nối chúng trở lại thành $x_1 \cdots x_n$. Với một vị nhóm $M$, ánh xạ $\eta_{U(M)}$ biến $m$ thành từ một chữ cái $(m)$, và $U(\varepsilon_M)$ nhân nó ra thành $m$.

::: figure fig:adj-triangles {fig=f6-adj-triangles width=0.9}
Hai đẳng thức tam giác, kiểm tra cho phép liên hợp vị nhóm tự do. Bên trái: $F(\eta_X)$ rồi đến $\varepsilon_{F(X)}$ là cấu xạ đồng nhất của $F(X)$. Bên phải: $\eta_{G(Y)}$ rồi đến $G(\varepsilon_Y)$ là cấu xạ đồng nhất của $G(Y)$. Ở đây $F$ gửi một tập đến vị nhóm tự do gồm các từ của nó, $G$ quên cấu trúc, $\eta_X$ gửi một chữ cái đến từ có độ dài một, và $\varepsilon_M$ nhân ra một từ gồm các phần tử của một vị nhóm $M$. Chương trình kiểm tra đẳng thức bên trái trên mọi từ có độ dài nhiều nhất $3$ trên $X = \{a, b\}$: $F(\eta_X)$ biến một từ thành từ gồm các từ một chữ cái của nó, và $\varepsilon_{F(X)}$ ghép nối chúng trở lại. Nó kiểm tra đẳng thức bên phải cho vị nhóm $\mathbb{Z}/3$ với phép cộng và cho $\{0, 1\}$ với phép nhân: một phần tử $m$ trở thành từ $(m)$, và từ này nhân ra thành $m$.
:::

## Kiểm tra các đẳng thức tam giác bằng máy

Với các phạm trù hữu hạn, @thm:adj-unit-counit biến câu hỏi “đây có phải là một phép liên hợp không?” thành một phép kiểm tra hữu hạn. Gói `galois` lưu một phạm trù hữu hạn bằng các bảng của @sec:cat-definition, một hàm tử bằng hai bảng của nó, và một phép biến đổi tự nhiên bằng danh sách các thành phần của nó. Phương thức `Check` của kiểu `Adjunction` trước hết kiểm tra rằng $F$ và $G$ là các hàm tử. Sau đó nó kiểm tra rằng mỗi $\eta_x$ đi từ $x$ đến $G(F(x))$ và mỗi $\varepsilon_y$ đi từ $F(G(y))$ đến $y$, rằng $\eta$ và $\varepsilon$ là tự nhiên, và rằng hai đẳng thức tam giác đúng.

::: algorithm alg:adj-triangles (Các đẳng thức tam giác của một phép liên hợp giữa các phạm trù hữu hạn)
1. kiểm tra rằng $F$ và $G$ là các hàm tử, và rằng các thành phần của $\eta$ và $\varepsilon$ có đúng các đầu mút
2. với mỗi cấu xạ $f \colon x \to x'$ của $\mathcal{C}$, kiểm tra rằng $G(F(f)) \circ \eta_x = \eta_{x'} \circ f$
3. với mỗi cấu xạ $g \colon y \to y'$ của $\mathcal{D}$, kiểm tra rằng $g \circ \varepsilon_y = \varepsilon_{y'} \circ F(G(g))$
4. với mỗi vật $x$ của $\mathcal{C}$
5. | kiểm tra rằng $\varepsilon_{F(x)} \circ F(\eta_x) = 1_{F(x)}$
6. với mỗi vật $y$ của $\mathcal{D}$
7. | kiểm tra rằng $G(\varepsilon_y) \circ \eta_{G(y)} = 1_{G(y)}$
:::

::: lean alg:adj-triangles
:::

Hai vòng lặp cuối là các dòng sau của gói.

```go file=examples/F6/galois/galois.go region=triangles
for x := 0; x < C.Objects; x++ {
    if D.Comp[a.Counit[F.Ob[x]]][F.Mor[a.Unit[x]]] != D.Id[F.Ob[x]] {
        return fmt.Errorf("galois: the left triangle fails at %d", x)
    }
}
for y := 0; y < D.Objects; y++ {
    if C.Comp[G.Mor[a.Counit[y]]][a.Unit[G.Ob[y]]] != C.Id[G.Ob[y]] {
        return fmt.Errorf("galois: the right triangle fails at %d", y)
    }
}
```

Phép thử `TestTriangles` lấy một phạm trù $\mathcal{C}$ với các vật $0$, $1$ và $2$, và các cấu xạ $u \colon 0 \to 1$, $v \colon 0 \to 2$ và $p, q \colon 1 \to 2$ với $p \circ u = q \circ u = v$. Vật $0$ là vật đầu. Cho $\mathsf{1}$ là phạm trù có một vật và một cấu xạ, cho $F \colon \mathsf{1} \to \mathcal{C}$ chọn vật $0$, và cho $G \colon \mathcal{C} \to \mathsf{1}$ là hàm tử duy nhất. Đối đơn vị tại $y$ là cấu xạ $0 \to y$, và `Check` chấp nhận phép liên hợp $F \dashv G$. Khi $F$ chọn vật $1$ thay vào đó, không có cấu xạ $1 \to 0$ nào làm đối đơn vị được, nên không lựa chọn nào qua được, và `Check` bác bỏ lựa chọn mà phép thử thử. Tổng quát, một hàm tử $\mathsf{1} \to \mathcal{C}$ chọn một vật $X$ là liên hợp trái của $\mathcal{C} \to \mathsf{1}$ đúng khi $X$ là vật đầu. Thật vậy, song ánh $\mathcal{C}(X, Y) \cong \mathsf{1}(\ast, \ast)$ nói rằng có đúng một cấu xạ $X \to Y$ với mỗi $Y$.

## Mũi tên phổ dụng

Nhóm tự do $F(S)$ cùng ánh xạ $\eta_S$ là một mũi tên phổ dụng: mọi ánh xạ từ $S$ đến một nhóm đều phân tích qua nó theo đúng một cách. Một liên hợp trái là một cách chọn một mũi tên phổ dụng cho mỗi vật.

::: definition def:adj-universal-arrow (Mũi tên phổ dụng)
Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử, và cho $X$ là một vật của $\mathcal{C}$. Một **mũi tên phổ dụng** từ $X$ đến $G$ là một cặp $(A, \eta)$ gồm một vật $A$ của $\mathcal{D}$ và một cấu xạ $\eta \colon X \to G(A)$ có tính chất sau. Với mỗi vật $Y$ của $\mathcal{D}$ và mỗi $f \colon X \to G(Y)$, có đúng một $h \colon A \to Y$ với $G(h) \circ \eta = f$. Đối ngẫu, một mũi tên phổ dụng từ một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ đến một vật $Y$ của $\mathcal{D}$ là một cặp $(B, \varepsilon)$ với $\varepsilon \colon F(B) \to Y$, sao cho mỗi $f \colon F(X) \to Y$ bằng $\varepsilon \circ F(h)$ với đúng một $h \colon X \to B$.
:::

::: lean def:adj-universal-arrow
:::

Một mũi tên phổ dụng từ $X$ đến $G$ là một phần tử phổ dụng của hàm tử $\mathcal{C}(X, G(-)) \colon \mathcal{D} \to \mathsf{Set}$, như trong @def:yon-universal-element: phần tử đó là $\eta \in \mathcal{C}(X, G(A))$, và hàm tử gửi $h$ đến $f \mapsto G(h) \circ f$. Vậy theo @thm:yon-unique, hai mũi tên phổ dụng $(A, \eta)$ và $(A', \eta')$ từ $X$ đến $G$ liên hệ với nhau bởi đúng một $h \colon A \to A'$ với $G(h) \circ \eta = \eta'$, và $h$ là một đẳng cấu. Ba ví dụ:

1. $(F(S), \eta_S)$ là một mũi tên phổ dụng từ tập $S$ đến $U \colon \mathsf{Grp} \to \mathsf{Set}$, theo @thm:pres-universal.
2. Với một nhóm $G$, ánh xạ thương $\pi \colon G \to G/G'$ là một mũi tên phổ dụng từ $G$ đến phép nhúng $\mathsf{Ab} \to \mathsf{Grp}$, theo A3, @prop:hom-abelianization.
3. Với một không gian chính quy hoàn toàn $X$, phép nhúng $\iota \colon X \to \beta X$ là một mũi tên phổ dụng từ $X$ đến phép nhúng các không gian Hausdorff compact vào $\mathsf{Top}$, theo G1, @def:tych-stone-cech.

::: theorem thm:adj-universal-arrows (Liên hợp trái từ các mũi tên phổ dụng)
Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử. Khi đó $G$ có một liên hợp trái đúng khi mỗi vật $X$ của $\mathcal{C}$ có một mũi tên phổ dụng $(A_X, \eta_X)$ đến $G$. Trong trường hợp này có đúng một cách biến $X \mapsto A_X$ thành một hàm tử $F$ sao cho $\eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F$ là tự nhiên, và khi đó $F \dashv G$ với đơn vị $\eta$.
:::

::: proof
Cho $\varphi$ là một phép liên hợp $F \dashv G$ với đơn vị $\eta$. Theo @thm:adj-unit-counit, $\varphi(h) = G(h) \circ \eta_X$. Vì $\varphi$ là một song ánh nên mỗi $f \colon X \to G(Y)$ bằng $G(h) \circ \eta_X$ với đúng một $h$. Vậy $(F(X), \eta_X)$ là một mũi tên phổ dụng.

Ngược lại, chọn một mũi tên phổ dụng $(A_X, \eta_X)$ cho mỗi $X$, và đặt $F(X) = A_X$. Với $u \colon X \to X'$, cấu xạ $\eta_{X'} \circ u \colon X \to G(F(X'))$ phân tích thành $G(h) \circ \eta_X$ với đúng một $h \colon F(X) \to F(X')$, và ta đặt $F(u) = h$. Vậy $G(F(u)) \circ \eta_X = \eta_{X'} \circ u$, đó là tính tự nhiên của $\eta$, và tính duy nhất cho thấy không có lựa chọn $F(u)$ nào khác làm cho $\eta$ tự nhiên. $F$ là một hàm tử: $1_{F(X)}$ phân tích $\eta_X$, và $F(u') \circ F(u)$ phân tích $\eta_{X''} \circ u' \circ u$, nên theo tính duy nhất, chúng là $F(1_X)$ và $F(u' \circ u)$.

Đặt $\varphi(h) = G(h) \circ \eta_X$ với $h \colon F(X) \to Y$. Nó là một song ánh theo tính chất phổ dụng. Nó tự nhiên theo $Y$, vì $\varphi(k \circ h) = G(k) \circ \varphi(h)$. Nó tự nhiên theo $X$: với $u \colon X' \to X$,
$$ \varphi(h \circ F(u)) = G(h) \circ G(F(u)) \circ \eta_{X'} = G(h) \circ \eta_X \circ u = \varphi(h) \circ u . $$
Vậy $\varphi$ là một phép liên hợp, và $\varphi(1_{F(X)}) = \eta_X$ là đơn vị của nó.
:::

::: lean thm:adj-universal-arrows
:::

Chứng minh chọn một mũi tên phổ dụng cho mỗi vật. Khi các vật tạo thành một lớp thực sự, như trong $\mathsf{Set}$, điều này dùng một dạng của tiên đề chọn cho các lớp, và các sách về nền tảng toán học bàn về điểm này. Trong các ví dụ của chương này có một lựa chọn tự nhiên, chẳng hạn nhóm các từ rút gọn. Theo đối ngẫu, $F \colon \mathcal{C} \to \mathcal{D}$ có một liên hợp phải đúng khi mỗi $Y$ có một mũi tên phổ dụng $(B_Y, \varepsilon_Y)$ từ $F$.

::: check chk:adj-definition
1. Với phép liên hợp nhóm abel tự do $\mathbb{Z}^{(-)} \dashv U$, hãy mô tả đối đơn vị $\varepsilon_A \colon \mathbb{Z}^{(U(A))} \to A$, và tính $\varepsilon_A(3 e_1 - 2 e_5)$ với $A = \mathbb{Z}/7$.
2. Kiểm tra đẳng thức tam giác thứ nhất của phép liên hợp nhóm tự do trên chữ cái $s$: tính $F(\eta_S)(s)$ rồi tính $\varepsilon_{F(S)}$ của nó.
3. Trong phép liên hợp nhóm tự do, cho $f \colon S \to U(G)$ là một ánh xạ. Chứng minh rằng $\varepsilon_G \circ F(f)$ là đồng cấu $\bar f$ của @thm:pres-universal, như @eq:adj-transpose dự đoán.
:::
