---
title: Tính nhất quán cho các hàm tử
source: content/F14-monoidal-categories/02-coherence/07-mlch-functors.md
source_hash: "3b8bdc0c"
translator: agent
reviewed_by: ""
---

Cho $F$ là một hàm tử monoidal và $X$, $Y$, $Z$ là ba vật. Ta có thể lập bao nhiêu ánh xạ từ $F(X) \otimes F(Y) \otimes F(Z)$ tới $F(X \otimes Y \otimes Z)$? Ta có thể ghép $X$ và $Y$ trước, hoặc $Y$ và $Z$ trước. Ta cũng có thể chèn các vật đơn vị bằng $\varphi_0$ rồi bỏ chúng đi. Mọi cách này có cho cùng một ánh xạ không?

## Ánh xạ cấu trúc lặp

Ta làm việc với một hàm tử monoidal lỏng $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$. Cho $X_s$ là các vật của $\mathcal{C}$ với $s \in S$, và cho $F X$ là họ các vật $F(X_s)$ của $\mathcal{D}$. Với một từ $v$, ta có vật $v(X)$ của $\mathcal{C}$ và vật $v(F X)$ của $\mathcal{D}$. Với $v = (a \otimes b) \otimes I$, đó là $(X_a \otimes X_b) \otimes I$ và $(F(X_a) \otimes F(X_b)) \otimes I$. *Ánh xạ tiêu chuẩn* $\varphi_v \colon v(FX) \to F(v(X))$ được định nghĩa bằng đệ quy, như trong chứng minh của @thm:mlch-coherence:
$$ \varphi_s = 1 , \qquad \varphi_I = \varphi_0 , \qquad \varphi_{v \otimes w} = \varphi_{v(X), w(X)} \circ (\varphi_v \otimes \varphi_w) . $$ {#eq:mlch-standard-map}

Còn có thể lập những ánh xạ nào khác? Xét các vật của $\mathcal{D}$ như $F(X \otimes Y) \otimes (F(Z) \otimes I)$. Một vật như thế được cho bởi một từ $u$, có các chữ đôi một khác nhau, và một từ $w_t$ cho mỗi chữ $t$ của $u$: ta đặt $F(w_t(X))$ vào chỗ của $t$. Ta gọi đó là một *từ hỗn hợp* $P$. Nếu ta lấy $w_t(FX)$ ở chỗ của $F(w_t(X))$, ta được một từ gồm các chữ trong $S$ và không chứa $F$, gọi là *khai triển* $P^\circ$ của $P$. Trong ví dụ $P = F(X \otimes Y) \otimes (F(Z) \otimes I)$, khai triển là $(x \otimes y) \otimes (z \otimes I)$. Một *bước* $P \to Q$ là một trong các ánh xạ sau, lấy tích tensor với các ánh xạ đồng nhất:

- một ánh xạ $\alpha$, $\lambda$ hoặc $\rho$ của $\mathcal{D}$, hoặc một nghịch đảo;
- một ánh xạ $F(g(X))$ bên trong một nhân tử, trong đó $g$ là một cấu xạ hình thức;
- một ánh xạ $\varphi \colon F(v(X)) \otimes F(w(X)) \to F((v \otimes w)(X))$, hoặc ánh xạ $\varphi_0 \colon I \to F(I)$.

::: theorem thm:mlch-iterated (Tính nhất quán cho một hàm tử monoidal)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử monoidal lỏng, và cho $X_s$ là các vật của $\mathcal{C}$ với $s \in S$.

1. Với mỗi cấu xạ hình thức $f \colon v \to w$ trên $S$,
$$ F(f(X)) \circ \varphi_v = \varphi_w \circ f(FX) . $$ {#eq:mlch-iterated}
2. Cho $v$ và $w$ là các từ có cùng dãy chữ, và $c \colon v \to w$ là cấu xạ hình thức. Khi đó mỗi hợp thành các bước từ $v(FX)$ tới $F(w(X))$ bằng $\varphi_w \circ c(FX)$. Nói riêng, hai hợp thành bất kỳ như thế bằng nhau.

Nếu $F$ là mạnh, thì phần 2 cũng đúng khi ta cho phép cả các nghịch đảo của $\varphi$ và $\varphi_0$ làm bước.
:::

::: proof
*Phần 1.* Chứng minh giống chứng minh của khẳng định @eq:mlch-claim, với $f(FX)$ ở chỗ của ánh xạ đồng nhất. Với $f = \alpha_{u, v, w}$, đẳng thức là đẳng thức thứ nhất của @def:mcc-monoidal-functor cho các vật $u(X)$, $v(X)$ và $w(X)$, hợp thành với $(\varphi_u \otimes \varphi_v) \otimes \varphi_w$. Ở đây tính tự nhiên của $\alpha$ trong $\mathcal{D}$ chuyển ba ánh xạ $\varphi_u$, $\varphi_v$, $\varphi_w$ qua $\alpha$. Với $f = \lambda_v$, ta có
$$ F(\lambda) \circ \varphi_{I \otimes v} = F(\lambda) \circ \varphi_{I, v(X)} \circ (\varphi_0 \otimes 1) \circ (1_I \otimes \varphi_v) = \lambda \circ (1_I \otimes \varphi_v) = \varphi_v \circ \lambda , $$
theo đẳng thức thứ hai của @def:mcc-monoidal-functor và tính tự nhiên của $\lambda$. Trường hợp của $\rho_v$ tương tự. Nếu @eq:mlch-iterated đúng cho $f$, hợp thành nó với $F(f(X))^{-1}$ ở bên trái và $f(FX)^{-1}$ ở bên phải để được đẳng thức cho $f^{-1}$. Ở đây không có nghịch đảo nào của $\varphi$. Với một hợp thành, dùng đẳng thức cho từng phần trong hai phần. Với $f \otimes f'$, dùng tính tự nhiên của $\varphi$ và luật hoán đổi.

*Phần 2.* Với một từ hỗn hợp $P$ cho bởi $u$ và các từ $w_t$, cho $\varphi_P \colon P^\circ(FX) \to P$ là tích tensor của các ánh xạ $\varphi_{w_t}$, với các dấu ngoặc của $u$. Ta khẳng định rằng với mỗi bước $h \colon P \to Q$ có một cấu xạ hình thức $h^\circ \colon P^\circ \to Q^\circ$ với
$$ h \circ \varphi_P = \varphi_Q \circ h^\circ(FX) . $$ {#eq:mlch-step}
Với một ánh xạ $\alpha$, $\lambda$, $\rho$ của $\mathcal{D}$ hoặc một nghịch đảo, đây là tính tự nhiên, với cùng ánh xạ đó trên các khai triển làm $h^\circ$. Với $F(g(X))$, đó là phần 1 với $h^\circ = g$. Với $\varphi$ và $\varphi_0$, đó là định nghĩa @eq:mlch-standard-map, và $h^\circ$ là một ánh xạ đồng nhất. Nếu $h$ được lấy tích tensor với các ánh xạ đồng nhất, thì $h^\circ$ cũng vậy.

Tính chất @eq:mlch-step chuyển sang các hợp thành. Vậy cho $h$ là một hợp thành các bước từ $P = v(FX)$ tới $Q = F(w(X))$. Ở đây $\varphi_P = 1$ và $\varphi_Q = \varphi_w$, nên $h = \varphi_w \circ h^\circ(FX)$ với một cấu xạ hình thức $h^\circ \colon v \to w$. Theo @thm:mlch-coherence chỉ có một cấu xạ như thế, nên $h^\circ = c$. Nếu $F$ là mạnh, thì mọi $\varphi_P$ là đẳng cấu, và một bước $h$ thỏa mãn @eq:mlch-step có một nghịch đảo với cùng tính chất đó.
:::

Với một từ $v$ có mọi dấu ngoặc ở bên phải và không có vật đơn vị, ta được một ánh xạ tiêu chuẩn
$$ F(X_1) \otimes F(X_2) \otimes \dots \otimes F(X_n) \to F(X_1 \otimes X_2 \otimes \dots \otimes X_n) , $$
và với $n = 0$ nó là $\varphi_0$. Với hàm tử không gian vectơ tự do, nó gửi $e_{x_1} \otimes \dots \otimes e_{x_n}$ tới $e_{(x_1, \dots, x_n)}$. Một hàm tử lỏng không cho ánh xạ nào theo chiều kia, từ $F$ của tích tới các nhân tử. Epstein đã chứng minh một định lý thuộc loại này cho các phạm trù có một phép đối xứng [@epstein1966b].

## Một hàm tử ngặt

Theo @thm:mlch-strictification, ta có thể thay một phạm trù monoidal bằng một phạm trù ngặt. Ta cũng có thể thay một hàm tử monoidal mạnh bằng một hàm tử ngặt không? Cách dựng $\mathcal{E}(\mathcal{C})$ không giúp được: một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ không gửi một tự hàm tử của $\mathcal{C}$ tới một tự hàm tử của $\mathcal{D}$. Ta dùng một phép ngặt hóa khác, có các vật là các dãy hữu hạn.

::: proposition prop:mlch-strict-functor (Phép ngặt hóa của một hàm tử)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử monoidal mạnh. Có các phạm trù monoidal ngặt $\mathcal{C}'$ và $\mathcal{D}'$, các tương đương monoidal $E \colon \mathcal{C} \to \mathcal{C}'$ và $E' \colon \mathcal{D} \to \mathcal{D}'$, và một hàm tử monoidal ngặt $G \colon \mathcal{C}' \to \mathcal{D}'$ sao cho $G \circ E = E' \circ F$ như các hàm tử monoidal.
:::

::: proof
*Phạm trù $\mathcal{C}'$.* Một vật là một dãy hữu hạn $\mathbf{X} = (X_1, \dots, X_n)$ các vật của $\mathcal{C}$, với $n \ge 0$. Cho $[\mathbf{X}] = X_1 \otimes (X_2 \otimes (\cdots \otimes X_n))$ là tích với mọi dấu ngoặc ở bên phải, và $[()] = I$. Một cấu xạ $\mathbf{X} \to \mathbf{Y}$ là một cấu xạ $[\mathbf{X}] \to [\mathbf{Y}]$ của $\mathcal{C}$. Tích $\mathbf{X} \otimes \mathbf{Y}$ là dãy nối $(X_1, \dots, X_n, Y_1, \dots, Y_m)$. Theo @thm:mlch-coherence có đúng một đẳng cấu hình thức
$$ c_{\mathbf{X}, \mathbf{Y}} \colon [\mathbf{X}] \otimes [\mathbf{Y}] \to [\mathbf{X} \otimes \mathbf{Y}] , $$
trong đó ta dùng một chữ cho mỗi vị trí của hai dãy, ngay cả khi một số vật bằng nhau. Với các cấu xạ $f \colon \mathbf{X} \to \mathbf{X}'$ và $g \colon \mathbf{Y} \to \mathbf{Y}'$, đặt
$$ f \otimes' g = c_{\mathbf{X}', \mathbf{Y}'} \circ (f \otimes g) \circ c_{\mathbf{X}, \mathbf{Y}}^{-1} . $$ {#eq:mlch-word-product}
Đây là một hàm tử, vì $\otimes$ là một hàm tử. Tích của các vật có tính kết hợp ngặt, và $()$ là một đơn vị ngặt.

Với các cấu xạ $f$, $g$ và $h$, ta so sánh $(f \otimes' g) \otimes' h$ và $f \otimes' (g \otimes' h)$. Theo @eq:mlch-word-product, cấu xạ thứ nhất là $d' \circ ((f \otimes g) \otimes h) \circ d^{-1}$, trong đó $d \colon ([\mathbf{X}] \otimes [\mathbf{Y}]) \otimes [\mathbf{Z}] \to [\mathbf{X} \otimes \mathbf{Y} \otimes \mathbf{Z}]$ là hình thức và $d'$ là cùng ánh xạ đó cho các đích. Cấu xạ thứ hai là $e' \circ (f \otimes (g \otimes h)) \circ e^{-1}$ với các ánh xạ hình thức $e$ và $e'$ từ cách đặt dấu ngoặc kia. Tính nhất quán nói rằng $d = e \circ \alpha$ và $d' = e' \circ \alpha$. Vậy hai cấu xạ bằng nhau theo tính tự nhiên của $\alpha$. Với $c_{(), \mathbf{X}} = \lambda$ và $c_{\mathbf{X}, ()} = \rho$, tính tự nhiên của $\lambda$ và $\rho$ cho $1_{()} \otimes' f = f = f \otimes' 1_{()}$. Vậy $\mathcal{C}'$ là một phạm trù monoidal ngặt.

*Hàm tử $E$.* Cho $E(X) = (X)$, dãy có một thành phần, và $E(f) = f$. Cho $(X, Y) \to (X \otimes Y)$ và $() \to (I)$ là các cấu xạ của $\mathcal{C}'$ cho bởi các ánh xạ đồng nhất của $X \otimes Y$ và của $I$. Chúng là các đẳng cấu tự nhiên. Trong các đẳng thức của @def:mcc-monoidal-functor cho $E$, mọi ánh xạ là cấu xạ hình thức của $\mathcal{C}$ giữa các từ có một chữ cho mỗi nhân tử. Vậy các đẳng thức này đúng theo @cor:mlch-diagrams. Hàm tử $E$ là đầy đủ và trung thành theo định nghĩa của các cấu xạ. Mỗi $\mathbf{X}$ đẳng cấu với $E([\mathbf{X}])$ qua ánh xạ đồng nhất của $[\mathbf{X}]$. Vậy $E$ là một tương đương monoidal. Phạm trù $\mathcal{D}'$ và hàm tử $E'$ được dựng từ $\mathcal{D}$ theo cùng cách.

*Hàm tử $G$.* Cho $G(X_1, \dots, X_n) = (F(X_1), \dots, F(X_n))$. Cho $\varphi_{\mathbf{X}} \colon [F\mathbf{X}] \to F([\mathbf{X}])$ là ánh xạ tiêu chuẩn @eq:mlch-standard-map cho từ có mọi dấu ngoặc ở bên phải. Nó là một đẳng cấu, vì $F$ là mạnh. Với $f \colon \mathbf{X} \to \mathbf{Y}$, đặt
$$ G(f) = \varphi_{\mathbf{Y}}^{-1} \circ F(f) \circ \varphi_{\mathbf{X}} \colon [F\mathbf{X}] \to [F\mathbf{Y}] . $$
Đây là một hàm tử, và trên các vật nó giữ $()$ và tích. Với tích của các cấu xạ, ta cần phần 1 của @thm:mlch-iterated cho cấu xạ hình thức $c_{\mathbf{X}, \mathbf{Y}}$:
$$ F(c_{\mathbf{X}, \mathbf{Y}}) \circ \varphi_{[\mathbf{X}], [\mathbf{Y}]} \circ (\varphi_{\mathbf{X}} \otimes \varphi_{\mathbf{Y}}) = \varphi_{\mathbf{X} \otimes \mathbf{Y}} \circ c_{F\mathbf{X}, F\mathbf{Y}} . $$
Ta dùng đẳng thức này cho các nguồn và cho các đích của $f$ và $g$, và dùng tính tự nhiên của $\varphi$ ở giữa:
$$ \begin{aligned} \varphi_{\mathbf{X}' \otimes \mathbf{Y}'} \circ (G(f) \otimes' G(g)) &= \varphi_{\mathbf{X}' \otimes \mathbf{Y}'} \circ c_{F\mathbf{X}', F\mathbf{Y}'} \circ (G(f) \otimes G(g)) \circ c_{F\mathbf{X}, F\mathbf{Y}}^{-1} \\ &= F(c_{\mathbf{X}', \mathbf{Y}'}) \circ \varphi_{[\mathbf{X}'], [\mathbf{Y}']} \circ (F(f) \otimes F(g)) \circ (\varphi_{\mathbf{X}} \otimes \varphi_{\mathbf{Y}}) \circ c_{F\mathbf{X}, F\mathbf{Y}}^{-1} \\ &= F(c_{\mathbf{X}', \mathbf{Y}'}) \circ F(f \otimes g) \circ F(c_{\mathbf{X}, \mathbf{Y}})^{-1} \circ \varphi_{\mathbf{X} \otimes \mathbf{Y}} = F(f \otimes' g) \circ \varphi_{\mathbf{X} \otimes \mathbf{Y}} . \end{aligned} $$
Vậy $G(f) \otimes' G(g) = G(f \otimes' g)$, và $G$ là một hàm tử monoidal ngặt.

*Hình vuông.* Trên các vật, $G(E(X)) = (F(X)) = E'(F(X))$. Với một dãy có một thành phần, ánh xạ tiêu chuẩn là ánh xạ đồng nhất, nên $G(E(f)) = F(f) = E'(F(f))$. Theo @prop:mnct-compose, cấu trúc của $G \circ E$ là $G$ áp dụng cho ánh xạ đồng nhất của $X \otimes Y$, xem như một cấu xạ $(X, Y) \to (X \otimes Y)$. Đó là $1^{-1} \circ F(1) \circ \varphi_{X, Y} = \varphi_{X, Y}$. Cấu trúc của $E' \circ F$ cũng là $\varphi_{X, Y}$. Với vật đơn vị, cả hai đều là $\varphi_0$.
:::

Hai đường đi quanh hình vuông bằng nhau, chứ không chỉ đẳng cấu. Cái giá là một phạm trù lớn: dãy $(X, Y)$ đẳng cấu với dãy $(X \otimes Y)$ nhưng không bằng nó.

::: check chk:mlch-functors
1. Cho $F$ là lỏng. Viết hai hợp thành các bước từ $F(X) \otimes F(Y)$ tới $F(X \otimes Y)$, một hợp thành chỉ dùng $\varphi$ và một hợp thành chèn một vật đơn vị vào giữa các nhân tử.
2. Cho $F$ là một đồng cấu của các vị nhóm, xem như một hàm tử monoidal. $\mathcal{C}'$ là gì với một vị nhóm $M$, và $G$ là gì?
:::
