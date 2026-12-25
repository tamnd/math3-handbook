---
title: "Bài tập"
source: content/G13-schemes/10-smooth-morphisms/exercises.md
source_hash: "fb83c8d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:smo-seven {level=1}
Tính $f(a + \varepsilon)$ với $f = x^7$ và với $f = x^7 - x$, cho mọi $a \in \mathbb{F}_7$. Hai cấu xạ $x \mapsto f(x)$ là étale tại những điểm nào của $\mathbb{A}^1$ trên $\mathbb{F}_7$?
:::

::: exercise exr:smo-double-point {level=1}
Cho $B = k[x]/(x^2)$. Tìm $\Omega_{B/k}$ và số chiều của nó trên $k$ nếu $k$ có đặc số $2$, và nếu đặc số là $3$. Với những đặc số nào thì $\Omega_{B/k}$ là một $B$-môđun tự do?
:::

::: exercise exr:smo-nodal-five {level=1}
Cho $X$ là đường cong $y^2 = x^3 + x^2$ trên $\mathbb{F}_5$. Tìm tất cả các điểm của $X$ trên $\overline{\mathbb{F}}_5$ mà tại đó $X$ không trơn. Tìm các vectơ tiếp xúc tại $(0, 0)$ và tại $(-1, 0)$.
:::

::: exercise exr:smo-cubic-quintic {level=1}
1. Tìm bó chính tắc của một đường cong bậc ba trơn và của một đường cong bậc năm trơn trong $\mathbb{P}^2_k$.
2. Với những số nguyên tố $p$ nào thì đường cong $x_0^5 + x_1^5 + x_2^5 = 0$ trơn trên $\mathbb{F}_p$?
:::

::: exercise exr:smo-quadratic-rings {level=2}
Cho $d$ là một số nguyên không phải là số chính phương, và $B = \mathbb{Z}[\sqrt{d}]$.

1. Tìm $\Omega_{B/\mathbb{Z}}$, số phần tử của nó, và độ dài của nó như một nhóm abel.
2. Trên những số nguyên tố nào thì $\operatorname{Spec} B \to \operatorname{Spec}\mathbb{Z}$ là étale?
3. Làm tương tự với $\mathbb{Z}[\frac{1 + \sqrt{5}}{2}]$, và so sánh với $\mathbb{Z}[\sqrt{5}]$.
:::

::: exercise exr:smo-conic-three {level=2}
Cho $X \subset \mathbb{P}^2_{\mathbb{Z}}$ là đường conic $x^2 + y^2 = 3z^2$. Tìm các số nguyên tố xấu của $X$ và của phần afin $z \neq 0$ của nó, tức là các số nguyên tố $p$ mà thớ không trơn với số chiều tương đối $1$. Cũng tìm tất cả các điểm mà tại đó $X \to \operatorname{Spec}\mathbb{Z}$ không trơn.
:::

::: exercise exr:smo-etale-field {level=2}
Cho $k$ là một trường và $X \to \operatorname{Spec} k$ là một cấu xạ kiểu hữu hạn. Chứng tỏ rằng nó là étale khi và chỉ khi $X$ là hợp rời của hữu hạn lược đồ $\operatorname{Spec} K_i$, trong đó các $K_i$ là các mở rộng hữu hạn tách được của $k$.
:::

::: exercise exr:smo-composition {level=2}
Chứng minh phần 2 của @prop:smo-permanence.
:::

::: exercise exr:smo-product-map {level=2}
Cho $k$ là một trường và $m : \mathbb{A}^2_k \to \mathbb{A}^1_k$ là cấu xạ $(x, y) \mapsto xy$. Chứng tỏ rằng $m$ trơn với số chiều tương đối $1$ bên ngoài gốc tọa độ, và không trơn tại gốc tọa độ. Sau đó tìm các điểm mà tại đó $(x, y) \mapsto x^2y$ là trơn.
:::

::: exercise exr:smo-products {level=2}
Cho $X$ và $Y$ là các lược đồ trên $S$, và cho $p$ và $q$ là các phép chiếu của $X \times_S Y$.

1. Chứng tỏ rằng $\Omega_{X \times_S Y/S} \cong p^\ast\Omega_{X/S} \oplus q^\ast\Omega_{Y/S}$.
2. Cho $X$ và $Y$ trơn trên một trường $k$, với số chiều tương đối $a$ và $b$. Chứng tỏ rằng $\omega_{X \times Y} \cong p^\ast\omega_X \otimes q^\ast\omega_Y$. Với $\mathbb{P}^1_k \times \mathbb{P}^1_k$ thì $\omega$ là gì?
:::

::: exercise exr:smo-lean {level=2 lean=true}
Phát biểu và chứng minh bằng Lean rằng môđun các vi phân của một vành đa thức $R[x_i : i \in I]$ trên $R$ là tự do.
:::

::: lean exr:smo-lean
:::

::: exercise exr:smo-fifty {level=2 compute=true}
1. Tìm các số nguyên tố xấu của $50$ đường cong $y^2 + y = x^3 + ax + b$ với $-2 \le a \le 2$ và $0 \le b \le 9$. Số nguyên tố $3$ là xấu với bao nhiêu đường cong trong số đó? Có bao nhiêu đường cong chỉ có một số nguyên tố xấu?
2. Chứng tỏ rằng $p$ là xấu khi và chỉ khi $p$ chia hết $64a^3 + 27(4b + 1)^2$.
:::

::: exercise exr:smo-open-diagonal {level=3}
1. Cho $f : X \to S$ có kiểu hữu hạn địa phương. Chứng tỏ rằng $f$ không phân nhánh khi và chỉ khi đường chéo $\Delta : X \to X \times_S X$ là một phép nhúng mở.
2. Cho $i : Y \to X$ là một phép nhúng đóng và là étale. Chứng tỏ rằng $i$ cũng là một phép nhúng mở.
:::

::: exercise exr:smo-etale-maps {level=3}
Cho $X$ và $Y$ là étale trên $S$. Chứng tỏ rằng mỗi $S$-cấu xạ $h : X \to Y$ là étale. Chứng minh dùng phần nào của giả thiết về $Y$?
:::

::: exercise exr:smo-not-reduced {level=3}
Cho $k = \mathbb{F}_p(t)$, cho $X = \operatorname{Spec} k[x, y]/(x^p - ty^p)$, và cho $U \subset X$ là tập mở $y \neq 0$.

1. Tìm các vành địa phương của $U$, và chứng tỏ rằng $U$ là chính quy với số chiều $1$. Lược đồ $X$ có chính quy tại gốc tọa độ không?
2. Cho $k' = k(t^{1/p})$. Chứng tỏ rằng $U \times_k \operatorname{Spec} k'$ không rút gọn, và $X$ không trơn trên $k$ tại điểm nào.
3. Bây giờ cho $k = \mathbb{F}_p(s, t)$. Chứng tỏ rằng đường cong xạ ảnh $x^p + sy^p + tz^p = 0$ trong $\mathbb{P}^2_k$ là chính quy và không trơn ở điểm nào.
:::

::: exercise exr:smo-section {level=3}
Cho $X \to S$ là trơn với số chiều tương đối $d$, cho $\sigma : S \to X$ là một lát cắt, và cho $x = \sigma(s)$. Chứng tỏ rằng có một lân cận mở $U$ của $x$ và các tọa độ étale $g_1, \dots, g_d$ trên $U$ sao cho $\sigma(S) \cap U$ là lược đồ con đóng $g_1 = \dots = g_d = 0$ của $U$.
:::

::: exercise exr:smo-dense {level=3}
1. Cho $k$ là hoàn chỉnh và $X$ là một lược đồ rút gọn có kiểu hữu hạn địa phương trên $k$. Chứng tỏ rằng các điểm mà tại đó $X$ trơn trên $k$ tạo thành một tập mở trù mật.
2. Cho một ví dụ về một lược đồ rút gọn có số chiều $1$ trên $\mathbb{F}_p(t)$ mà với nó tập này là rỗng.
:::

::: exercise exr:smo-minkowski {level=4 source=minkowski1891}
Cho $X$ là một lược đồ liên thông, khác rỗng, và $f : X \to \operatorname{Spec}\mathbb{Z}$ là một cấu xạ étale hữu hạn.

1. Cho $x \in X$ là một điểm đóng trên số nguyên tố $p$. Chứng tỏ rằng $\mathcal{O}_{X,x}$ là một vành định giá rời rạc với iđêan tối đại $(p)$. Hãy viết $X$ gần $x$ bằng $n$ phương trình với $n$ biến, và dùng vành chính quy $\mathbb{Z}[x_1, \dots, x_n]$.
2. Chứng tỏ rằng $X = \operatorname{Spec}\mathcal{O}_K$ với một trường số $K$, và không có số nguyên tố nào phân nhánh trong $K$.
3. Dùng một định lý của lý thuyết số để chứng tỏ rằng $f$ là một đẳng cấu. Vậy $\operatorname{Spec}\mathbb{Z}$ không có phủ étale hữu hạn liên thông nào có bậc lớn hơn $1$.
:::

## Cùng trao đổi

1. “Chính quy là một tính chất của một không gian, còn trơn là một tính chất của một họ.” Hãy giải thích câu này cho một người bạn với $\operatorname{Spec}\mathbb{Z}[i]$ và với $x^p = t$.
2. Đạo hàm của $x^p$ là $0$ trong đặc số $p$, nhưng $x^p$ không phải là hằng số. Những khẳng định nào của giải tích sai vì lý do này? Những khẳng định nào của chương này cần một trường hoàn chỉnh?
3. Một nhà tôpô học gọi một ánh xạ là một phép phủ nếu về mặt địa phương nó là tích với một không gian rời rạc. Khái niệm “étale” giữ lại điều gì từ đó, và nó bỏ đi điều gì?

Dự án: chọn một đường cong $y^2 = x^3 + ax + b$ với các số nguyên $a$ và $b$, và tìm các số nguyên tố xấu của nó bằng chương trình. Tại mỗi điểm kỳ dị, hãy tìm các vectơ tiếp xúc và dạng bậc $2$ trong phương trình tại điểm này. Dạng ấy là một tích của hai dạng tuyến tính trên $\mathbb{F}_p$, trên $\mathbb{F}_{p^2}$, hay nó là một bình phương? Lập một bảng cho mười đường cong.
