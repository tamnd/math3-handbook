---
title: "Tiêu chuẩn của tính riêng"
source: content/G13-schemes/06-separated-and-proper/07-vlc-valuative-proper.md
source_hash: "b8e9b683"
translator: agent
reviewed_by: ""
---

## Đúng một phép nâng

Tính tách nghĩa là một điểm chuyển động có nhiều nhất một giới hạn. Tính riêng đòi hỏi thêm rằng nó có một giới hạn. Như trong @sec:vlc-valuative-separated, phép thử chạy trên mọi vành định giá.

::: theorem thm:vlc-proper (Tiêu chuẩn định giá của tính riêng)
Cho $f : X \to S$ là một cấu xạ tựa tách kiểu hữu hạn. Khi đó $f$ là riêng khi và chỉ khi mỗi biểu đồ định giá cho $f$ có đúng một phép nâng.
:::

::: proof
*Đúng một phép nâng cho tính riêng.* Theo @thm:vlc-separated, $f$ là tách. Theo @lem:vlc-lifts, mỗi phép đổi cơ sở của $f$ có một phép nâng cho mỗi biểu đồ, và nó là tựa compact. Vậy chỉ cần chứng minh điều sau: một cấu xạ tựa compact $f : X \to S$ có một phép nâng cho mỗi biểu đồ là một ánh xạ đóng. Ta dùng @cor:vlc-closed-map.

Cho $x \in X$, và cho $s'$ là một điểm đặc biệt hóa của $s = f(x)$. Cho $K = \kappa(x)$, và cho $\sigma : \kappa(s) \to K$ là đồng cấu cho bởi $f$. Theo @prop:vlc-valuation, có một vành định giá $R$ của $K$ và một cấu xạ $b : \operatorname{Spec} R \to S$. Nó biến điểm đóng thành $s'$, và $b \circ j$ là cấu xạ của cặp $(s, \sigma)$. Cấu xạ này là $f \circ i_x$, với cấu xạ chính tắc $i_x : \operatorname{Spec} K \to X$. Vậy $(i_x, b)$ là một biểu đồ định giá. Cho $c$ là một phép nâng, và cho $x'$ là ảnh của điểm đóng qua $c$. Khi đó $x'$ là một điểm đặc biệt hóa của $x$, vì $c$ liên tục và biến điểm tổng quát thành $x$. Ta cũng có $f(x') = s'$.

*Tính riêng cho đúng một phép nâng.* Một cấu xạ riêng là tách, nên có nhiều nhất một phép nâng theo @thm:vlc-separated. Cho $(a, b)$ là một biểu đồ, và cho $X_R = X \times_S \operatorname{Spec} R$. Cặp $(a, j)$ cho một cấu xạ $a' : \operatorname{Spec} K \to X_R$ trên $\operatorname{Spec} R$. Cho $\xi$ là điểm ảnh của nó. Các đồng cấu $K \to \kappa(\xi) \to K$ có hợp thành $\mathrm{id}_K$. Vậy $\kappa(\xi) = K$.

Cho $Z = \overline{\{\xi\}} \subseteq X_R$ với cấu trúc rút gọn của nó. Nó là một lược đồ nguyên với trường hàm $K$. Vì $f$ là đóng phổ dụng, ảnh của $Z$ trong $\operatorname{Spec} R$ là đóng. Ảnh này chứa điểm tổng quát, nên nó chứa điểm đóng. Cho $z \in Z$ là một điểm trên điểm đóng, và $O = \mathcal{O}_{Z,z}$. Khi đó
$$ R \subseteq O \subseteq K , \qquad \mathfrak{m}_R \subseteq \mathfrak{m}_O . $$ {#eq:vlc-domination}
Ta khẳng định rằng $O = R$. Cho $e \in O$ với $e \notin R$. Vì $R$ là một vành định giá, $e^{-1} \in \mathfrak{m}_R \subseteq \mathfrak{m}_O$. Khi đó $1 = e \cdot e^{-1} \in \mathfrak{m}_O$, mâu thuẫn. Vậy cấu xạ chính tắc của điểm $z$ là một cấu xạ $\operatorname{Spec} R = \operatorname{Spec} O \to Z \to X_R$ trên $\operatorname{Spec} R$. Tại điểm tổng quát nó là $a'$. Vậy nó là một phép nâng của biểu đồ gồm $a'$ và cấu xạ đồng nhất của $\operatorname{Spec} R$. Theo @lem:vlc-lifts, hợp thành của nó với $X_R \to X$ là một phép nâng của $(a, b)$.
:::

::: lean thm:vlc-proper
:::

Đây là **tiêu chuẩn định giá của tính riêng**. Chứng minh cho thấy mỗi giả thiết có vai trò gì.

- Chiều “tính riêng cho đúng một phép nâng” chỉ dùng giả thiết $f$ là tách và đóng phổ dụng.
- Điều kiện “có một phép nâng cho mỗi biểu đồ” cho tính “đóng phổ dụng” mà chỉ cần giả thiết tựa compact. Ta cần giả thiết này cho @cor:vlc-closed-map. Hợp rời của vô hạn bản sao của $\operatorname{Spec} k$ có đúng một phép nâng cho mỗi biểu đồ trên $k$. Nó không tựa compact, và ta thấy trong @chk:vlc-valuative-proper rằng nó không đóng phổ dụng.
- Điều kiện “nhiều nhất một phép nâng” cho tính “tách” khi có giả thiết tựa tách, như trong @thm:vlc-separated.
- Tính kiểu hữu hạn không phải là một hệ quả của các phép nâng. Nó là một phần của định nghĩa cấu xạ riêng.

Trong nửa sau của chứng minh, vành định giá là tối đại trong số các vành con địa phương của $K$ theo quan hệ trội hơn, theo nghĩa của @eq:vlc-domination. Vành địa phương $O$ của tập đóng không thể lớn hơn, nên nó là $R$. Với vành địa phương tại một điểm nút, lập luận này không dùng được, và ta sẽ thấy một ví dụ trong mục tiếp theo.

::: example ex:vlc-projective-space (Không gian xạ ảnh là riêng)
Cho $S$ là một lược đồ. Khi đó $\mathbb{P}^n_S \to S$ là riêng. Nó là tách theo @prop:vlc-examples và có kiểu hữu hạn. Vì $\mathbb{P}^n_S$ là một phép đổi cơ sở của $\mathbb{P}^n_{\mathbb{Z}}$, ta có thể giả sử $S = \operatorname{Spec}\mathbb{Z}$. Khi đó biểu đồ không đặt điều kiện nào lên $b$, và ta phải thác triển một điểm $[a_0 : \dots : a_n]$ của $\mathbb{P}^n_{\mathbb{Z}}(K)$ thành một điểm với giá trị trong $R$.

Cho $v$ là định giá của $R$. Chọn $i$ sao cho $v(a_i)$ là nhỏ nhất trong các giá trị. Khi đó $a_i \ne 0$, và mọi $a_j/a_i$ nằm trong $R$. Vectơ $(a_0/a_i, \dots, a_n/a_i)$ có một thành phần là $1$, nên nó là unimodular trong $R^{n+1}$. Theo @thm:schm-local-points, nó là một điểm trong $\mathbb{P}^n_{\mathbb{Z}}(R)$, và nó thác triển điểm đã cho.

Cũng định lý ấy cho thấy điểm này là duy nhất. Cho $\alpha, \beta \in R^{n+1}$ là unimodular với $\beta = \lambda\alpha$ và $\lambda \in K^\times$. Một $\alpha_i$ nào đó là khả nghịch, nên $\lambda = \beta_i\alpha_i^{-1} \in R$. Do đối xứng, $\lambda^{-1} \in R$. Vậy $\lambda$ là một phần tử khả nghịch của $R$, và $[\alpha] = [\beta]$ trên $R$.
:::

Đây là tính chất của $\mathbb{P}^n$ mà ta đã thấy trong @sec:schm-projective-points với $R = \mathbb{Z}_{(p)}$. Khi ấy nó là một quy tắc cho các phân số: khử các mẫu số, và rút nhân tử chung ra ngoài. Bây giờ nó có một cái tên. Một lược đồ con đóng của $\mathbb{P}^n_S$ cũng là riêng trên $S$, theo @prop:vlc-finite-proper và @prop:vlc-proper-rules. Chương 7 trở lại với ví dụ này, với một chứng minh thứ hai bằng phép khử.

## Cần những vành định giá nào

::: example ex:vlc-line-criterion (Hai trường hợp điều kiện không thỏa mãn)
1. *Đường thẳng afin.* Cho $R = k[t]_{(t)}$. Điểm $t^{-1} \in \mathbb{A}^1_k(K)$ không nằm trong $R$. Vậy không có phép nâng, và $\mathbb{A}^1_k$ không phải là riêng.
2. *Đường thẳng có hai gốc.* Cho $X$ là lược đồ này, với các mảnh $U_1$ và $U_2$. Mỗi biểu đồ cho $X \to \mathbb{A}^1_k$ có một phép nâng, vì $a$ rơi vào một $U_i$, và $U_i \to \mathbb{A}^1_k$ là một đẳng cấu. Biểu đồ của điểm $t$ có hai phép nâng. Vậy ở đây ta có sự tồn tại mà không có tính duy nhất.
:::

Như trong mục trước, các vành định giá rời rạc là đủ trên một cơ sở tốt. Cho $S$ là Noether địa phương và $f$ có kiểu hữu hạn. Nếu mỗi biểu đồ định giá với một vành định giá rời rạc có đúng một phép nâng thì $f$ là riêng. Ta không chứng minh điều này ở đây [@stacksproject2026, Tag 0CM5]. Chứng minh cần thêm một bước. Ta đã kiểm tra mọi phép đổi cơ sở của $f$, và một lược đồ trên $S$ không nhất thiết là Noether. Nhưng với một $f$ tựa compact, chỉ cần kiểm tra các phép đổi cơ sở sang $\mathbb{A}^m_S$ với mọi $m \ge 0$ [@stacksproject2026, Tag 05JX]. Với cả hai giả thiết, $\mathbb{A}^m_S$ và $\mathbb{A}^m_X$ là Noether địa phương, và dạng mạnh hơn của @thm:dede-existence áp dụng được. Trong @exr:vlc-dvr-not-enough, cơ sở không phải là Noether. Ở đó mọi biểu đồ với các vành định giá rời rạc có đúng một phép nâng, nhưng cấu xạ không phải là riêng.

::: check chk:vlc-valuative-proper
1. Cho $R$ là một vành định giá với trường các thương $K \ne R$. Đưa ra một biểu đồ cho $\operatorname{Spec} K \to \operatorname{Spec} R$ không có phép nâng.
2. Cho $X$ là hợp rời của các bản sao của $\operatorname{Spec} k$, mỗi $n \in \mathbb{N}$ ứng với một bản sao. Với một trường vô hạn $k$, tìm một tập con đóng của $X \times_k \mathbb{A}^1_k$ có ảnh trong $\mathbb{A}^1_k$ không đóng.
3. Tìm giới hạn trong $\mathbb{P}^2$ trên $R = \mathbb{Z}_{(3)}$ của điểm $[1/3 : 2 : 5/9]$.
4. Chứng minh của “tính riêng cho đúng một phép nâng” dùng ở đâu giả thiết $R$ là một vành định giá, chứ không chỉ là một miền nguyên địa phương?
:::
