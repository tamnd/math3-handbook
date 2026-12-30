---
title: "Các mã"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/04-freu-codes.md
source_hash: "8ff38ea6"
translator: agent
reviewed_by: ""
---

Trong mục này và mục sau, $(X, x_0)$ là một kiểu có điểm gốc trong $\mathcal{U}_i$ và là $n$-liên thông, với $n \ge 0$. Ta muốn chỉ ra rằng mỗi kiểu $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ với $u : \mathrm{N} = \mathrm{N}$ đều co rút được. Giống như trong Chương 8, ta đặt các kiểu này vào một họ trên mọi đường xuất phát từ cực bắc, và gọi các giá trị của họ đó là các mã. Ở phía trên cực nam, các mã là các kiểu gồm các kinh tuyến (@fig:freu-codes):
$$ \mathrm{Code}_{\mathrm{N}}(u) := \Big\lVert \textstyle\sum_{x : X} \sigma(x) = u \Big\rVert_{2n} , \qquad \mathrm{Code}_{\mathrm{S}}(q) := \Big\lVert \textstyle\sum_{x : X} m_x = q \Big\rVert_{2n} , $$
với $u : \mathrm{N} = \mathrm{N}$ và $q : \mathrm{N} = \mathrm{S}$. Vậy $\mathrm{Code}_{\mathrm{N}}(u) \equiv \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ và $\mathrm{Code}_{\mathrm{S}}(q) \equiv \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$.

::: figure fig:freu-codes {fig=f11-freu-codes width=0.75}
Các mã ở phía trên hai cực. Ở phía trên một vòng $u$ tại $\mathrm{N}$, mã là một điểm $x_2$ cùng với một đường $\sigma(x_2) = u$. Ở phía trên một đường $q$ tới $\mathrm{S}$, mã là một điểm $x$ cùng với một đường $m_x = q$. Dọc theo kinh tuyến $m_{x_1}$, vòng $u$ đi tới $u \bullet m_{x_1}$, và tương đương $E_{x_1, u}$ mang các mã đi theo.
:::

## Hai công cụ

Công cụ thứ nhất tính phép vận chuyển trong một họ các thớ đã chặt cụt. Cho $h : X \to Z$ và $k : V \to Z$ là các ánh xạ, $t : v = v'$ là một đường trong $V$, và $s : h(x) = k(v)$. Khi đó
$$ \mathrm{transport}^{w \mapsto \lVert \sum_{y} h(y) = k(w) \rVert_{2n}}\big(t, \lvert (x, s) \rvert\big) = \big\lvert (x, s \bullet \mathrm{ap}_k(t)) \big\rvert . $$ {#eq:freu-transport}
Tại $t \equiv \mathrm{refl}$, cả hai vế là $\lvert (x, s) \rvert$, vì $s \bullet \mathrm{refl} \equiv s$, nên quy nạp đường trên $t$ cho đường cần tìm. Ở đây và về sau, $\lvert \cdot \rvert$ là $\lvert \cdot \rvert_{2n}$.

Công cụ thứ hai là một lát cắt của hai biến, lấy từ @thm:freu-wedge-connectivity. Đặt $P(x_1, x_2) := \mathrm{Code}_{\mathrm{S}}(\sigma(x_2) \bullet m_{x_1})$, một họ các $(n + n)$-kiểu trên $X \times X$. Trên hai trục, ta dùng các đường
$$ \begin{aligned} \beta_{x_1} &:= \mathrm{lu}_{m_{x_1}}^{-1} \bullet \mathrm{ap}_{- \bullet m_{x_1}}(\sigma_0)^{-1} : m_{x_1} = \sigma(x_0) \bullet m_{x_1} , \\ \alpha_{x_2} &:= \mathrm{ap}_{m_{x_2} \bullet -}(\iota'_{m_{x_0}})^{-1} \bullet \mathrm{assoc}_{m_{x_2}, m_{x_0}^{-1}, m_{x_0}} : m_{x_2} = \sigma(x_2) \bullet m_{x_0} . \end{aligned} $$
Đường $\alpha_{x_2}$ xuất phát từ $m_{x_2} \equiv m_{x_2} \bullet \mathrm{refl}$. Đặt $f(x_1) := \lvert (x_1, \beta_{x_1}) \rvert$ và $g(x_2) := \lvert (x_2, \alpha_{x_2}) \rvert$. Cả $\beta_{x_0}$ và $\alpha_{x_0}$ đều là các đường $m_{x_0} = (m_{x_0} \bullet m_{x_0}^{-1}) \bullet m_{x_0}$. Chúng bằng nhau: trong cả hai công thức, thay $m_{x_0}$ bằng một đường bất kỳ $r : \mathrm{N} = y$ với $y$ tự do, rồi dùng quy nạp đường có gốc trên $r$. Tại $r \equiv \mathrm{refl}$, mọi đường trong hai công thức đều là $\mathrm{refl}$, nên cả hai đều là $\mathrm{refl}$. Gọi $c : \beta_{x_0} = \alpha_{x_0}$ là đường ta thu được, và $p := \mathrm{ap}_{s \mapsto \lvert (x_0, s) \rvert}(c) : f(x_0) = g(x_0)$.

@thm:freu-wedge-connectivity, với $A := B := X$ và bậc liên thông $n$ cho cả hai, bây giờ cho
$$ e : \textstyle\prod_{x_1, x_2 : X} \mathrm{Code}_{\mathrm{S}}(\sigma(x_2) \bullet m_{x_1}) , \quad H_1 : \prod_{x_1} e(x_1, x_0) = f(x_1) , \quad H_2 : \prod_{x_2} e(x_0, x_2) = g(x_2) . $$
Bậc $2n$ của các mã là bậc lớn nhất mà tại đó định lý dựng được $e$.

## Họ mã

Đặt $R(z) := (\mathrm{N} = z) \to \mathcal{U}_i$ với $z : \Sigma X$, một kiểu trong $\mathcal{U}_{i+1}$. Với một đường $p$ trong $\Sigma X$, gọi $L_p$ là tương đương của phần 1 của @lem:hits-over-functions. Ta lấy nó cho họ $z \mapsto (\mathrm{N} = z)$ và kiểu $Y := \mathcal{U}_i$, trong vũ trụ $\mathcal{U}_{i+1}$. Ở phía trên $p := m_{x_1}$, nó cho
$$ L_{m_{x_1}} : \big(\mathrm{Code}_{\mathrm{N}} =^R_{m_{x_1}} \mathrm{Code}_{\mathrm{S}}\big) \simeq \textstyle\prod_{u : \mathrm{N} = \mathrm{N}} \mathrm{Code}_{\mathrm{N}}(u) = \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1}) , $$
vì $\mathrm{transport}^{z \mapsto \mathrm{N} = z}(m_{x_1}, u) \equiv u \bullet m_{x_1}$ theo phần 2 của @thm:pths-transport-paths.

::: lemma lem:freu-codes (Các mã) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so a family of types defined over a suspension has no counterpart there"}
Cho $(X, x_0)$ trong $\mathcal{U}_i$ là một kiểu có điểm gốc và $n$-liên thông, với $n \ge 0$, và cho $e$ như trên. Có các tương đương
$$ E_{x_1, u} : \mathrm{Code}_{\mathrm{N}}(u) \simeq \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1}) \qquad (x_1 : X,\ u : \mathrm{N} = \mathrm{N}) $$
với $E_{x_1, u}(\lvert (x_2, r) \rvert) \equiv \mathrm{transport}^{v \mapsto \mathrm{Code}_{\mathrm{S}}(v \bullet m_{x_1})}(r, e(x_1, x_2))$. Có một họ $\mathrm{Code} : \prod_{y : \Sigma X} \big((\mathrm{N} = y) \to \mathcal{U}_i\big)$ với $\mathrm{Code}(\mathrm{N}) \equiv \mathrm{Code}_{\mathrm{N}}$ và $\mathrm{Code}(\mathrm{S}) \equiv \mathrm{Code}_{\mathrm{S}}$, và với mỗi $x_1 : X$ có một đường
$$ L_{m_{x_1}}\big(\mathrm{apd}_{\mathrm{Code}}(m_{x_1})\big) = \lambda u.\, \mathrm{ua}(E_{x_1, u}) . $$
Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm cho hai vũ trụ này.
:::

::: proof
Bước 1: các ánh xạ. Cố định $x_1$ và $u$. Kiểu $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ là một $2n$-kiểu. Vậy đệ quy trên phép chặt cụt định nghĩa $E_{x_1, u}$ bằng giá trị của nó tại $\lvert (x_2, r) \rvert$ với $r : \sigma(x_2) = u$, và ta lấy giá trị nêu trong phát biểu. Ở đây $e(x_1, x_2)$ nằm trên $v \equiv \sigma(x_2)$, và $r$ mang nó tới $v \equiv u$.

Bước 2: các ánh xạ tại $x_0$ là các tương đương. Với $r : \sigma(x_2) = u$, đặt $\varphi(r) := \alpha_{x_2} \bullet \mathrm{ap}_{- \bullet m_{x_0}}(r) : m_{x_2} = u \bullet m_{x_0}$. Ánh xạ $- \bullet m_{x_0}$ là một tương đương, với nghịch đảo $- \bullet m_{x_0}^{-1}$, nên $\mathrm{ap}_{- \bullet m_{x_0}}$ là một tương đương theo @thm:eqvt-ap-equivalence. Phép nối với $\alpha_{x_2}$ cũng là một tương đương, nên mỗi $\varphi$ là một tương đương. Theo @thm:eqvt-total, $\mathrm{tot}(\varphi) : \mathrm{fib}_\sigma(u) \to \mathrm{fib}_{\mathrm{merid}}(u \bullet m_{x_0})$ là một tương đương, và $F_u := \lVert \mathrm{tot}(\varphi) \rVert_{2n}$ cũng vậy, theo phần 3 của @lem:trnc-functor. Ta chỉ ra rằng $E_{x_0, u}(d) = F_u(d)$ với mỗi $d$. Đây là các đường trong một $2n$-kiểu, nên nhờ quy nạp trên phép chặt cụt, ta có thể lấy $d \equiv \lvert (x_2, r) \rvert$. Khi đó
$$ \begin{aligned} E_{x_0, u}(\lvert (x_2, r) \rvert) &\equiv \mathrm{transport}(r, e(x_0, x_2)) = \mathrm{transport}(r, \lvert (x_2, \alpha_{x_2}) \rvert) \\ &= \lvert (x_2, \alpha_{x_2} \bullet \mathrm{ap}_{- \bullet m_{x_0}}(r)) \rvert \equiv F_u(\lvert (x_2, r) \rvert) , \end{aligned} $$
theo $H_2(x_2)$, theo @eq:freu-transport với $h := \mathrm{merid}$ và $k := - \bullet m_{x_0}$, và theo phần 1 của @lem:trnc-functor. Vậy $E_{x_0, u}$ là một tương đương theo @lem:eqvt-homotopic-equivalence.

Bước 3: các ánh xạ tại mỗi $x_1$ là các tương đương. Đặt $I(x_1) := \prod_{u} \mathrm{biinv}(E_{x_1, u})$. Theo @thm:uafe-equivalence-property và phần 4 của @thm:ntyp-closure, mỗi $I(x_1)$ là một mệnh đề. Ở đây ta dùng $n \ge 0$: kiểu $X$ là $0$-liên thông theo @lem:trnc-connected-lower, nên $\hat x_0 : \mathbf{1} \to X$ là $(-1)$-liên thông theo @prop:trnc-point-connected. Phần 1 của @thm:trnc-connected-induction tại bậc $-1$ mở rộng phần tử của $I(x_0)$ có từ Bước 2 thành một lát cắt của $I$.

Bước 4: họ mã. Định nghĩa $\mathrm{Code} := \mathrm{ind}_{\sqcup}(h, k, G) : \prod_{y : \Sigma X} R(y)$ theo @def:hits-pushout, với $h(\star) := \mathrm{Code}_{\mathrm{N}}$, $k(\star) := \mathrm{Code}_{\mathrm{S}}$ và
$$ G(x_1) := L_{m_{x_1}}^{-1}\big(\lambda u.\, \mathrm{ua}(E_{x_1, u})\big) : \mathrm{Code}_{\mathrm{N}} =^R_{m_{x_1}} \mathrm{Code}_{\mathrm{S}} . $$
Các hàm tạo điểm tính được theo phán đoán, nên $\mathrm{Code}(\mathrm{N}) \equiv \mathrm{Code}_{\mathrm{N}}$ và $\mathrm{Code}(\mathrm{S}) \equiv \mathrm{Code}_{\mathrm{S}}$. Đường $\beta_{\sqcup}(x_1) : \mathrm{apd}_{\mathrm{Code}}(m_{x_1}) = G(x_1)$, cùng với $\mathrm{ap}_{L_{m_{x_1}}}$ và đường $L(L^{-1}(\psi)) = \psi$, cho khẳng định cuối cùng.

Về các tiên đề: Bước 4 dùng tính đơn trị cho $\mathcal{U}_i$ trong $\mathrm{ua}$, và tính ngoại diên của hàm cho $\mathcal{U}_{i+1}$ trong @lem:hits-over-functions. Các Bước 2 và 3 cùng lát cắt $e$ dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$ và tính ngoại diên của hàm cho $\mathcal{U}_i$, thông qua các kết quả được dẫn.
:::

Hai cạnh của $e$ có hai nhiệm vụ khác nhau. Cạnh $g$ cùng với $H_2$ làm cho $E_{x_0, u}$ là một tương đương. Cạnh $f$ cùng với $H_1$ được dùng trong @sec:freu-proof, để tính một phép vận chuyển. Đường tại góc của hình vuông hoàn toàn không được dùng đến.

::: check chk:freu-codes

1. Vì sao áp dụng được đệ quy trên phép chặt cụt trong Bước 1, và vì sao áp dụng được quy nạp trên phép chặt cụt trong Bước 2?
2. Ngoài bổ đề liên thông của tổng nêm, bước nào dùng $n \ge 0$?
3. Vì sao $\mathrm{Code}$ được định nghĩa bằng $\mathrm{ind}_{\sqcup}$ mà không bằng $\mathrm{rec}_{\sqcup}$?
:::
