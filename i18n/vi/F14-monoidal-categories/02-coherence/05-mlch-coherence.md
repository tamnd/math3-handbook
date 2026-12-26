---
title: Định lý nhất quán
source: content/F14-monoidal-categories/02-coherence/05-mlch-coherence.md
source_hash: "30cb7f9e"
translator: agent
reviewed_by: ""
---

Trong một phạm trù monoidal ngặt, mọi cấu xạ hình thức là ánh xạ đồng nhất. Mỗi phạm trù monoidal tương đương với một phạm trù monoidal ngặt. Vậy có vẻ như mọi biểu đồ hình thức giao hoán. Nhưng còn một chỗ hổng: tương đương $\Lambda$ là một hàm tử mạnh chứ không phải ngặt. Nó gửi $\alpha$ tới một cấu xạ chỉ là đồng nhất sai khác các ánh xạ $\varphi$. Ta phải theo dõi các ánh xạ này.

## Phát biểu

::: theorem thm:mlch-coherence (Định lý nhất quán của Mac Lane)
Cho $S$ là một tập hợp, và cho $v$ và $w$ là các từ trên $S$. Nếu $\bar v = \bar w$, thì có đúng một cấu xạ $v \to w$ trong phạm trù monoidal tự do $\mathcal{F}(S)$, và nó là một đẳng cấu. Nếu $\bar v \neq \bar w$, thì không có cấu xạ nào.
:::

::: corollary cor:mlch-diagrams (Các biểu đồ hình thức giao hoán)
Cho $\mathcal{C}$ là một phạm trù monoidal, và cho $X_s$ là các vật của $\mathcal{C}$ với $s \in S$.

1. Nếu $f, g \colon v \to w$ là các cấu xạ hình thức, thì $f(X) = g(X)$. Vậy mỗi biểu đồ hình thức trong $\mathcal{C}$ giao hoán.
2. Các đẳng cấu $f(X) \colon v(X) \to w(X)$ tự nhiên theo các vật $X_s$.
:::

Kế hoạch chứng minh @thm:mlch-coherence:

1. Sự tồn tại: ta đưa mỗi từ về dạng chuẩn của nó, bằng cách dời các dấu ngoặc sang phải và bỏ các vật đơn vị.
2. Để chứng minh tính duy nhất, ta áp dụng hàm tử $\Lambda$ của @thm:mlch-strictification cho $\mathcal{C} = \mathcal{F}(S)$. Với mỗi từ $v$, ta dựng một đẳng cấu $\varphi_v \colon N(v) \to \Lambda(v)$, trong đó $N(v)$ chỉ phụ thuộc vào $\bar v$.
3. Mỗi phần tử sinh $f \colon v \to w$ thỏa mãn $\Lambda(f) \circ \varphi_v = \varphi_w$. Tính chất này chuyển sang mọi cấu xạ hình thức.
4. Vậy $\Lambda(f) = \varphi_w \circ \varphi_v^{-1}$ chỉ phụ thuộc vào $v$ và $w$. Hàm tử $\Lambda$ là trung thành, nên $f$ cũng chỉ phụ thuộc vào $v$ và $w$.

## Chứng minh

::: proof
*Không có cấu xạ nào nếu các dãy chữ khác nhau.* Nguồn và đích của mỗi $\alpha$, $\lambda$ và $\rho$ có cùng dãy chữ, và nguồn và đích của các ánh xạ đồng nhất và của các nghịch đảo cũng vậy. Tính chất này chuyển sang các hợp thành. Nó chuyển sang $f \otimes f'$, vì $\overline{v \otimes v'} = \bar v \, \bar v'$. Vậy mỗi cấu xạ hình thức đi giữa hai từ có cùng dãy chữ.

*Sự tồn tại.* Trước hết ta chứng minh rằng với mọi dãy hữu hạn $p$ và $q$ các chữ, có một cấu xạ hình thức $j_{p, q} \colon r(p) \otimes r(q) \to r(p \, q)$ giữa các dạng chuẩn. Nếu $p = ()$, lấy $\lambda$. Nếu $q = ()$, lấy $\rho$. Bây giờ cho cả hai không rỗng. Ta dùng quy nạp theo độ dài của $p$. Nếu $p = s$ là một chữ, thì $s \otimes r(q) = r(s \, q)$, và ta lấy ánh xạ đồng nhất. Nếu $p = s \, p'$ với $p' \neq ()$, lấy
$$ (s \otimes r(p')) \otimes r(q) \xrightarrow{\alpha} s \otimes (r(p') \otimes r(q)) \xrightarrow{1 \otimes j_{p', q}} s \otimes r(p' \, q) = r(p \, q) . $$
Tiếp theo ta chứng minh rằng mỗi từ $v$ có một cấu xạ hình thức $n_v \colon v \to r(\bar v)$. Với một chữ và với $I$, lấy ánh xạ đồng nhất. Với $v = u \otimes w$, lấy $n_v = j_{\bar u, \bar w} \circ (n_u \otimes n_w)$. Mọi cấu xạ hình thức là đẳng cấu. Vậy nếu $\bar v = \bar w$, thì $n_w^{-1} \circ n_v \colon v \to w$ là một cấu xạ hình thức.

*Các ánh xạ $\varphi_v$.* Cho $\Lambda \colon \mathcal{F}(S) \to \mathcal{D}$ là hàm tử của @thm:mlch-strictification với $\mathcal{C} = \mathcal{F}(S)$, nên $\mathcal{D} = \mathcal{E}(\mathcal{F}(S))$ là ngặt. Với một từ $v$ có $\bar v = s_1, \dots, s_n$, cho
$$ N(v) = \Lambda(s_1) \otimes \Lambda(s_2) \otimes \dots \otimes \Lambda(s_n) , $$
và $N(v) = I$ khi $n = 0$. Ta không cần dấu ngoặc, vì $\mathcal{D}$ là ngặt, và $N(v \otimes w) = N(v) \otimes N(w)$. Ta định nghĩa các đẳng cấu $\varphi_v \colon N(v) \to \Lambda(v)$ bằng đệ quy. Với một chữ, $\varphi_s$ là ánh xạ đồng nhất. Với từ $I$, nó là ánh xạ $\varphi_0 \colon I \to \Lambda(I)$. Với một tích, nó là
$$ \varphi_{v \otimes w} = \varphi_{v, w} \circ (\varphi_v \otimes \varphi_w) \colon N(v) \otimes N(w) \to \Lambda(v) \otimes \Lambda(w) \to \Lambda(v \otimes w) . $$ {#eq:mlch-phi-recursion}

*Khẳng định.* Với mỗi cấu xạ hình thức $f \colon v \to w$, ta có
$$ \Lambda(f) \circ \varphi_v = \varphi_w . $$ {#eq:mlch-claim}
Cả hai vế bắt đầu ở $N(v) = N(w)$. Ta kiểm tra khẳng định cho các phần tử sinh rồi cho các cách ghép chúng.

*Phép kết hợp.* Hai cách đặt dấu ngoặc cho
$$ \begin{aligned} \varphi_{(u \otimes v) \otimes w} &= \varphi_{u \otimes v, w} \circ (\varphi_{u, v} \otimes 1) \circ (\varphi_u \otimes \varphi_v \otimes \varphi_w) , \\ \varphi_{u \otimes (v \otimes w)} &= \varphi_{u, v \otimes w} \circ (1 \otimes \varphi_{v, w}) \circ (\varphi_u \otimes \varphi_v \otimes \varphi_w) . \end{aligned} $$
Phép kết hợp của $\mathcal{D}$ là một ánh xạ đồng nhất. Vậy đẳng thức thứ nhất của @def:mcc-monoidal-functor cho $\Lambda$ là $\Lambda(\alpha_{u, v, w}) \circ \varphi_{u \otimes v, w} \circ (\varphi_{u, v} \otimes 1) = \varphi_{u, v \otimes w} \circ (1 \otimes \varphi_{v, w})$. Ta hợp thành với $\varphi_u \otimes \varphi_v \otimes \varphi_w$ và được khẳng định cho $\alpha_{u, v, w}$. @fig:mlch-ladder cho thấy bước này với ba chữ.

*Các phép đơn vị.* Ta có $\varphi_{I \otimes v} = \varphi_{I, v} \circ (\varphi_0 \otimes \varphi_v) = \varphi_{I, v} \circ (\varphi_0 \otimes 1) \circ \varphi_v$. Đẳng thức thứ hai của @def:mcc-monoidal-functor với $\lambda = 1$ trong $\mathcal{D}$ nói rằng $\Lambda(\lambda_v) \circ \varphi_{I, v} \circ (\varphi_0 \otimes 1) = 1$. Vậy $\Lambda(\lambda_v) \circ \varphi_{I \otimes v} = \varphi_v$. Đẳng thức thứ ba cho khẳng định với $\rho_v$.

*Các cách ghép.* Khẳng định đúng cho các ánh xạ đồng nhất. Nếu nó đúng cho $f \colon u \to v$ và $g \colon v \to w$, thì $\Lambda(g \circ f) \circ \varphi_u = \Lambda(g) \circ \varphi_v = \varphi_w$. Nếu nó đúng cho $f \colon v \to w$, thì $\Lambda(f^{-1}) \circ \varphi_w = \Lambda(f)^{-1} \circ \Lambda(f) \circ \varphi_v = \varphi_v$. Nếu nó đúng cho $f \colon v \to w$ và $f' \colon v' \to w'$, thì tính tự nhiên của $\varphi$ cho
$$ \Lambda(f \otimes f') \circ \varphi_{v \otimes v'} = \varphi_{w, w'} \circ (\Lambda(f) \otimes \Lambda(f')) \circ (\varphi_v \otimes \varphi_{v'}) = \varphi_{w, w'} \circ (\varphi_w \otimes \varphi_{w'}) = \varphi_{w \otimes w'} . $$
Mỗi cấu xạ hình thức được lập bằng các cách này, nên @eq:mlch-claim đúng cho mọi cấu xạ hình thức.

*Tính duy nhất.* Cho $f, g \colon v \to w$ là các cấu xạ hình thức. Theo @eq:mlch-claim, $\Lambda(f) = \varphi_w \circ \varphi_v^{-1} = \Lambda(g)$. Hàm tử $\Lambda$ là trung thành, nên $f = g$.
:::

::: figure fig:mlch-ladder {fig=f14-mlch-ladder width=0.95}
Khẳng định cho phép kết hợp. Hai cột là các công thức dựng $\varphi_v$ và $\varphi_w$, với $v = (a \otimes b) \otimes c$ và $w = a \otimes (b \otimes c)$. Chúng bắt đầu ở cùng một vật $N$ và trước hết ghép hai trong số các nhân tử, $a, b$ ở bên trái và $b, c$ ở bên phải. Hàng cuối là $\Lambda(\alpha)$. Hình vuông ngoài là quy tắc của một hàm tử monoidal cho ba nhân tử, với một ánh xạ đồng nhất ở chỗ của phép kết hợp của phạm trù ngặt.
:::

::: proof
*Chứng minh @cor:mlch-diagrams.* Theo @thm:mlch-coherence, $f = g$ trong $\mathcal{F}(S)$, nên $f(X) = \operatorname{ev}_X(f) = \operatorname{ev}_X(g) = g(X)$. Một biểu đồ hình thức là ảnh của một biểu đồ trong $\mathcal{F}(S)$, và ở đó hai hợp thành bất kỳ có cùng nguồn và cùng đích thì bằng nhau.

Với phần 2, cho $h_s \colon X_s \to Y_s$ là các cấu xạ của $\mathcal{C}$. Với một từ $v$, cho $v(h) \colon v(X) \to v(Y)$ là cấu xạ mà ta được khi đặt $h_s$ cho mỗi chữ và $1_I$ cho mỗi $I$. Ta phải chứng minh $w(h) \circ f(X) = f(Y) \circ v(h)$. Với $f = \alpha$, $\lambda$ hoặc $\rho$, đây là tính tự nhiên của các ánh xạ này trong $\mathcal{C}$. Nó chuyển sang các nghịch đảo, các hợp thành và, theo luật hoán đổi, các tích tensor.
:::

Cùng với @thm:mlch-strictification, điều này chứng minh định lý nhất quán như F6 phát biểu (@thm:mcc-coherence). Ta đã dùng ngũ giác, tam giác và định lý Kelly, ngoài ra không dùng gì khác.

## Cách dùng định lý

::: example ex:mlch-one-line (Một đẳng thức trong một dòng)
Trong một phạm trù monoidal, ta so sánh hai ánh xạ từ $((A \otimes I) \otimes B) \otimes C$ tới $A \otimes (B \otimes C)$. Ánh xạ thứ nhất bỏ ngay vật đơn vị rồi dời các dấu ngoặc:
$$ \alpha_{A, B, C} \circ ((\rho_A \otimes 1_B) \otimes 1_C) . $$
Ánh xạ thứ hai dời các dấu ngoặc trước và bỏ vật đơn vị ở cuối:
$$ (1_A \otimes \lambda_{B \otimes C}) \circ (1_A \otimes \alpha_{I, B, C}) \circ \alpha_{A, I \otimes B, C} \circ (\alpha_{A, I, B} \otimes 1_C) . $$
Cả hai là cấu xạ hình thức từ $((a \otimes I) \otimes b) \otimes c$ tới $a \otimes (b \otimes c)$, nên chúng bằng nhau theo @cor:mlch-diagrams. Một chứng minh bằng tay dùng đẳng thức thứ nhất của @thm:mnct-kelly, tính tự nhiên của $\alpha$ và tam giác, theo thứ tự này.
:::

*Một quy ước cho tập sách này.* Từ đây trở đi ta viết $A \otimes B \otimes C$ không có dấu ngoặc, và ta viết $A$ thay cho $I \otimes A$ và $A \otimes I$. Ta bỏ $\alpha$, $\lambda$ và $\rho$ trong các công thức, ở mọi chỗ mà định lý nhất quán cho phép. Một công thức không có dấu ngoặc thay cho bất kỳ công thức nào mà ta được khi đặt các dấu ngoặc và các cấu xạ hình thức vào những chỗ cần chúng. Theo @cor:mlch-diagrams, mỗi cách làm như thế cho cùng một cấu xạ, sau khi ta cố định các dấu ngoặc của nguồn và của đích. Chẳng hạn, cho $f \colon A \otimes B \to C$ và $g \colon D \to B \otimes E$. Công thức
$$ (f \otimes 1_E) \circ (1_A \otimes g) \colon A \otimes D \to C \otimes E $$
có một chỗ hở, vì $1_A \otimes g$ kết thúc ở $A \otimes (B \otimes E)$ còn $f \otimes 1_E$ bắt đầu ở $(A \otimes B) \otimes E$. Cấu xạ hình thức duy nhất vừa khớp là $\alpha_{A, B, E}^{-1}$. Trong phần còn lại của chương này, các ánh xạ ấy là chủ đề, nên ta vẫn viết chúng ra.

::: check chk:mlch-coherence
1. Trong chứng minh, ở đâu ta cần $\Lambda$ là trung thành, và ở đâu ta cần $\mathcal{D}$ là ngặt?
2. $\lambda_I = \rho_I$ có là một trường hợp của @cor:mlch-diagrams không? Ta có thể dùng điều này để chứng minh đẳng thức thứ ba của @thm:mnct-kelly không?
3. Viết ánh xạ $n_v$ của chứng minh với $v = (a \otimes b) \otimes (c \otimes d)$.
:::
