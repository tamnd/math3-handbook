---
title: "Phép hạ xuống"
source: content/G13-schemes/11-flat-morphisms/08-flm-descent.md
source_hash: "e5abf175"
translator: agent
reviewed_by: ""
---

## Dán bằng một vành

Cho $f_1, \dots, f_r$ sinh ra iđêan đơn vị của một vành $A$. Một môđun trên $A$ có thể được dán từ các môđun $N_i$ trên các vành $A_{f_i}$, vì các bó có thể dán được. Dữ liệu là các đẳng cấu trên các vành $A_{f_if_j}$, và điều kiện nằm trên các vành $A_{f_if_jf_l}$. Ta gộp tất cả vào một vành: cho $B = \prod_i A_{f_i}$ và $N = \prod_i N_i$. Ánh xạ $A \to B$ là phẳng trung thành, vì $\coprod_i D(f_i) \to \operatorname{Spec} A$ là phẳng và toàn ánh (@thm:flt-faithful). Ngoài ra
$$ B \otimes_A B = \prod_{i, j} A_{f_if_j}, \qquad B \otimes_A B \otimes_A B = \prod_{i, j, l} A_{f_if_jf_l} . $$
Ta có thể làm như vậy với *mọi* ánh xạ phẳng trung thành $A \to B$, chẳng hạn với $\mathbb{R} \to \mathbb{C}$, hay không? Ở đây $\operatorname{Spec} \mathbb{R}$ là một điểm, và trong tôpô Zariski không có gì để dán.

Trong mục này, $A \to B$ là một đồng cấu vành, và mọi tích tensor đều lấy trên $A$. Ta viết $B^{\otimes n}$ cho $B \otimes \dots \otimes B$ với $n$ nhân tử.

## Phức Amitsur

Cho $M$ là một $A$-môđun. Với $0 \le i \le n$, cho $e_i : M \otimes B^{\otimes n} \to M \otimes B^{\otimes (n + 1)}$ là ánh xạ đặt một số $1$ vào sau $i$ nhân tử $B$ đầu tiên:
$$ e_i(m \otimes b_1 \otimes \dots \otimes b_n) = m \otimes b_1 \otimes \dots \otimes b_i \otimes 1 \otimes b_{i + 1} \otimes \dots \otimes b_n . $$
Cho $d = \sum_{i = 0}^{n} (-1)^ie_i$. Ta có $e_je_i = e_ie_{j - 1}$ với $i < j$, nên các hạng tử của $d \circ d$ triệt tiêu nhau theo từng cặp, và $d \circ d = 0$. Dãy
$$ 0 \to M \xrightarrow{d} M \otimes B \xrightarrow{d} M \otimes B \otimes B \xrightarrow{d} \cdots $$ {#eq:flm-amitsur}
là **phức Amitsur** của $M$ cho $A \to B$. Hai ánh xạ đầu tiên của nó là $m \mapsto m \otimes 1$ và $m \otimes b \mapsto m \otimes 1 \otimes b - m \otimes b \otimes 1$.

::: theorem thm:flm-amitsur (Phức Amitsur là khớp) {lean="none: Mathlib không có phức Amitsur"}
Cho $A \to B$ là phẳng trung thành và $M$ là một $A$-môđun. Khi đó dãy @eq:flm-amitsur là khớp.
:::

::: proof
*Trường hợp thứ nhất: có một đồng cấu $\sigma : B \to A$ của các $A$-đại số.* Với $n \ge 0$, định nghĩa
$$ h : M \otimes B^{\otimes (n + 1)} \to M \otimes B^{\otimes n}, \qquad h(m \otimes b_1 \otimes \dots \otimes b_{n + 1}) = \sigma(b_1)m \otimes b_2 \otimes \dots \otimes b_{n + 1} . $$
Khi đó $he_0 = \operatorname{id}$ và $he_i = e_{i - 1}h$ với $i \ge 1$. Trên $M$ điều này cho $hd = \operatorname{id}$. Trên $M \otimes B^{\otimes n}$ với $n \ge 1$, nó cho
$$ hd = \operatorname{id} + \sum_{i = 1}^{n} (-1)^ie_{i - 1}h = \operatorname{id} - dh . $$
Nếu $dx = 0$ thì $x = d(hx)$. Vậy dãy là khớp.

*Trường hợp tổng quát.* Một dãy các $A$-môđun là khớp nếu nó khớp sau $\otimes_A B$, vì $B$ là phẳng trung thành (@prop:flt-faithful-module). Viết $A' = B$, $B' = B \otimes_A A'$ và $M' = M \otimes_A A'$. Lấy tích tensor của phức Amitsur của $M$ với $A'$, ta được phức Amitsur của $M'$ cho $A' \to B'$, $a' \mapsto 1 \otimes a'$. Ánh xạ này có một nghịch đảo trái $B' \to A'$, $b \otimes a' \mapsto ba'$. Vậy trường hợp thứ nhất áp dụng được.
:::

Nói riêng, $m \mapsto m \otimes 1$ là đơn ánh. Một phần tử $x \in M \otimes B$ đến từ $M$ khi và chỉ khi hai ảnh của nó trong $M \otimes B \otimes B$ bằng nhau. Với $B = \prod_i A_{f_i}$, đây là điều kiện bó cho $\widetilde{M}$.

## Dữ liệu hạ xuống

Khi nào thì một $B$-môđun đến từ $A$? Với một $B$-môđun $N$, hai môđun $N \otimes B$ và $B \otimes N$ trên $B \otimes B$ là các kéo lùi của $N$ theo hai phép chiếu của $\operatorname{Spec} B \times_{\operatorname{Spec} A} \operatorname{Spec} B$. Nếu $N = M \otimes B$ thì cả hai đều là kéo lùi của $M$, nên chúng đẳng cấu với nhau một cách tự nhiên.

::: definition def:flm-descent-datum (Dữ liệu hạ xuống) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $N$ là một $B$-môđun và $\varphi : N \otimes B \to B \otimes N$ là một đẳng cấu của các $B \otimes B$-môđun. Nó cho ba đẳng cấu của các $B \otimes B \otimes B$-môđun
$$ \varphi_{12} = \varphi \otimes \operatorname{id} : N \otimes B \otimes B \to B \otimes N \otimes B, \qquad \varphi_{23} = \operatorname{id} \otimes \varphi : B \otimes N \otimes B \to B \otimes B \otimes N $$
và $\varphi_{13} : N \otimes B \otimes B \to B \otimes B \otimes N$, trong đó $\varphi$ tác động lên các nhân tử ở hai đầu: nếu $\varphi(n \otimes c) = \sum_i b_i \otimes n_i$ thì $\varphi_{13}(n \otimes b \otimes c) = \sum_i b_i \otimes b \otimes n_i$. Nếu
$$ \varphi_{13} = \varphi_{23} \circ \varphi_{12} , $$ {#eq:flm-cocycle}
thì $\varphi$ là một **dữ liệu hạ xuống** trên $N$. Một ánh xạ $B$-tuyến tính $g : N \to N'$ là *tương thích* với các dữ liệu hạ xuống $\varphi$ và $\varphi'$ nếu $\varphi' \circ (g \otimes \operatorname{id}) = (\operatorname{id} \otimes g) \circ \varphi$.
:::

Điều kiện @eq:flm-cocycle là điều kiện đối chu trình của phép dán (@fig:flm-descent). Với một $A$-môđun $M$, môđun $M \otimes B$ có *dữ liệu hạ xuống chính tắc*
$$ \varphi_M\bigl((m \otimes b) \otimes b'\bigr) = b \otimes (m \otimes b') . $$ {#eq:flm-canonical}
Cả hai vế của @eq:flm-cocycle đều ánh xạ $(m \otimes b) \otimes b' \otimes b''$ đến $b \otimes b' \otimes (m \otimes b'')$.

::: figure fig:flm-descent {fig=g13-flm-descent width=0.95}
Phép hạ xuống cho $A \to B$. Bên dưới: các vành và các ánh xạ chèn thêm một số $1$. Bên trên: một môđun $N$ trên $B$, hai kéo lùi của nó lên $B \otimes B$ với đẳng cấu $\varphi$, và ba kéo lùi của nó lên $B \otimes B \otimes B$. Tam giác phải giao hoán. Khi đó $N$ đến từ một môđun $M$ trên $A$.
:::

::: theorem thm:flm-descent (Phép hạ xuống phẳng trung thành cho các môđun) {lean="none: chứng minh cần tính khớp của phức Amitsur, mà thư viện này chưa phát biểu"}
Cho $A \to B$ là phẳng trung thành.

1. Với các $A$-môđun $M$ và $M'$, ánh xạ $f \mapsto f \otimes \operatorname{id}$ là một song ánh từ $\operatorname{Hom}_A(M, M')$ đến tập các ánh xạ $B$-tuyến tính $M \otimes B \to M' \otimes B$ tương thích với các dữ liệu hạ xuống chính tắc.
2. Cho $\varphi$ là một dữ liệu hạ xuống trên $B$-môđun $N$, và cho
$$ M = \{ n \in N : \varphi(n \otimes 1) = 1 \otimes n \} . $$ {#eq:flm-descended}
Khi đó $M$ là một $A$-môđun con của $N$, và $\lambda : M \otimes B \to N$, $m \otimes b \mapsto bm$, là một đẳng cấu tương thích với $\varphi_M$ và $\varphi$.
:::

::: proof
*Phần 1.* Vì $M' \to M' \otimes B$ là đơn ánh, $f$ được xác định bởi $f \otimes \operatorname{id}$. Cho $g$ là tương thích, $m \in M$ và $g(m \otimes 1) = \sum_i m_i \otimes b_i$. Điều kiện cho phần tử $(m \otimes 1) \otimes 1$ là $\sum_i b_i \otimes (m_i \otimes 1) = \sum_i 1 \otimes (m_i \otimes b_i)$ trong $B \otimes (M' \otimes B)$. Vậy $\sum_i m_i \otimes b_i \otimes 1 = \sum_i m_i \otimes 1 \otimes b_i$. Theo @thm:flm-amitsur, có duy nhất một $f(m) \in M'$ với $g(m \otimes 1) = f(m) \otimes 1$. Ánh xạ $f$ là $A$-tuyến tính, vì $g$ là như vậy. Các ánh xạ $B$-tuyến tính $g$ và $f \otimes \operatorname{id}$ trùng nhau trên mọi $m \otimes 1$, nên chúng bằng nhau.

*Phần 2.* Ánh xạ $\delta : N \to B \otimes N$, $\delta(n) = 1 \otimes n - \varphi(n \otimes 1)$, là $A$-tuyến tính với hạt nhân $M$. Xét biểu đồ với các hàng
$$ 0 \to M \otimes B \to N \otimes B \xrightarrow{\delta \otimes \operatorname{id}} B \otimes N \otimes B , $$
$$ 0 \to N \xrightarrow{\iota} B \otimes N \xrightarrow{\partial} B \otimes B \otimes N , $$
trong đó $\iota(n) = 1 \otimes n$ và $\partial(b \otimes n) = 1 \otimes b \otimes n - b \otimes 1 \otimes n$. Hàng thứ nhất là khớp, vì $B$ phẳng trên $A$. Hàng thứ hai là phần đầu của phức Amitsur của $A$-môđun $N$, với các nhân tử theo một thứ tự khác và với một dấu khác. Vậy nó cũng khớp. Các ánh xạ dọc từ hàng thứ nhất đến hàng thứ hai là $\lambda$, $\varphi$ và $\varphi_{23}$.

Hình vuông bên trái giao hoán: $\varphi(m \otimes b) = (1 \otimes b)\varphi(m \otimes 1) = 1 \otimes bm = \iota(\lambda(m \otimes b))$. Với hình vuông bên phải, cho $\varphi(n \otimes c) = \sum_i b_i \otimes n_i$. Khi đó
$$ \varphi_{23}(1 \otimes n \otimes c) = \sum_i 1 \otimes b_i \otimes n_i, \qquad \varphi_{23}\bigl(\varphi(n \otimes 1) \otimes c\bigr) = \varphi_{23}\varphi_{12}(n \otimes 1 \otimes c) = \sum_i b_i \otimes 1 \otimes n_i , $$
trong đó đẳng thức cuối cùng là điều kiện đối chu trình. Hiệu của chúng là $\partial(\varphi(n \otimes c))$. Vậy hình vuông bên phải giao hoán.

Các ánh xạ $\varphi$ và $\varphi_{23}$ là song ánh. Do đó $\varphi$ ánh xạ hạt nhân của $\delta \otimes \operatorname{id}$ một cách song ánh lên hạt nhân của $\partial$. Theo hình vuông bên trái, $\lambda$ là song ánh. Cuối cùng
$$ \varphi\bigl(\lambda(m \otimes b) \otimes b'\bigr) = (b \otimes b')\varphi(m \otimes 1) = b \otimes b'm = (\operatorname{id} \otimes \lambda)\bigl(\varphi_M((m \otimes b) \otimes b')\bigr) , $$
nên $\lambda$ tương thích với các dữ liệu hạ xuống.
:::

Đây là **phép hạ xuống phẳng trung thành**: các môđun trên $A$ cũng là các môđun trên $B$ với một dữ liệu hạ xuống. Điều kiện đối chu trình là cần thiết, như trường hợp $B = A$ cho thấy. Ở đó $\varphi$ là một tự đẳng cấu của $N$, và @eq:flm-cocycle nói rằng $\varphi = \varphi^2$, nên $\varphi = \operatorname{id}$. Với $\varphi = -\operatorname{id}$ trên $N = \mathbb{Z}$, ta được $M = 0$, và $\lambda$ không phải là một đẳng cấu.

## Phép hạ xuống cho các lược đồ

Nếu $N$ là một $B$-đại số và $\varphi$ là một đẳng cấu vành thì $M$ là một vành con của $N$, và $\lambda$ là một đẳng cấu của các $B$-đại số. Vậy một lược đồ afin trên $\operatorname{Spec} B$ với một dữ liệu hạ xuống đến từ đúng một lược đồ afin trên $\operatorname{Spec} A$. Theo cùng cách đó, các bó tựa mạch lạc hạ xuống được theo mọi cấu xạ phẳng trung thành tựa compact. Ta phát biểu điều này mà không chứng minh [@grothendieck1971, Exposé VIII, Théorème 1.1]. Với các lược đồ tổng quát, một dữ liệu hạ xuống không nhất thiết đến từ một lược đồ trên đáy; xem [@gortzwedhorn2010, Chapter 14].

Các tính chất cũng hạ xuống được. Nếu một cấu xạ có một tính chất tốt sau một phép đổi cơ sở phẳng trung thành thì nó thường đã có tính chất này từ trước. Về “đẳng cấu” và “hữu hạn”, xem @exr:flm-isomorphism và @exr:flm-finite.

::: check chk:flm-descent
1. Cho $x \in L$ với một mở rộng trường $L/K$, và giả sử rằng $x \otimes 1 = 1 \otimes x$ trong $L \otimes_K L$. Chứng minh rằng $x \in K$.
2. Ánh xạ $\mathbb{Z} \to \mathbb{Q}$ là phẳng. Với những môđun $M$ nào thì $M \to M \otimes \mathbb{Q}$ không phải là đơn ánh? Chứng minh của @thm:flm-amitsur hỏng ở đâu?
3. Cho $B = A \times A$. Một $B$-môđun là gì, và một dữ liệu hạ xuống trên nó là gì?
4. Cho $\varphi$ là một dữ liệu hạ xuống trên $N$, và cho $\psi : N \to N$ là kéo lùi của nó theo phép nhân $B \otimes B \to B$. Chứng minh rằng $\psi = \operatorname{id}$.
:::
