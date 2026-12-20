---
title: Điểm bất động không cần tính co
source: content/N3-real-analysis/08-contractions/07-cmap-beyond.md
source_hash: "0e2ec81c"
translator: agent
reviewed_by: ""
---

Nguyên lý ánh xạ co đòi hỏi một hệ số đều $L < 1$, và @ex:cmap-no-fixed-point đã cho thấy điều kiện yếu hơn $d(f(x), f(y)) < d(x, y)$ là không đủ trên $\mathbb{R}$. Trên một không gian compact thì điều kiện đó đủ. Tính compact thay cho hệ số đều, giống như nó đã thay cho các cận đều trong Chương 4 và 5.

::: proposition prop:cmap-edelstein (Định lý Edelstein)
Cho $X$ là một không gian mêtric compact không rỗng, và cho $f \colon X \to X$ thỏa mãn
$$ d(f(x), f(y)) < d(x, y) \qquad \text{với mọi } x, y \in X \text{ mà } x \ne y . $$
Khi đó $f$ có đúng một điểm bất động $p$, và với mỗi $x_0 \in X$ các bước lặp $f^n(x_0)$ hội tụ về $p$.
:::

::: proof
Ánh xạ $f$ là một ánh xạ Lipschitz với hằng số $1$, nên nó liên tục, và $g(x) = d(x, f(x))$ cũng vậy. Theo @thm:mcont-extreme-value, $g$ đạt giá trị nhỏ nhất tại một điểm $p$ nào đó. Nếu $f(p) \ne p$, thì
$$ g(f(p)) = d(f(p), f(f(p))) < d(p, f(p)) = g(p) , $$
mâu thuẫn với cách chọn $p$. Vậy $f(p) = p$. Nếu $q$ là một điểm bất động thứ hai, thì $d(p, q) = d(f(p), f(q)) < d(p, q)$ trừ khi $p = q$. Sự hội tụ của các bước lặp là @exr:cmap-edelstein-iterates.
:::

::: lean prop:cmap-edelstein
:::

Định lý không cho tốc độ hội tụ, và các bước lặp có thể chậm.

::: example ex:cmap-sine (Các bước lặp của hàm sin)
Cho $f = \sin$ trên $X = [0, 1]$. Theo định lý giá trị trung bình, $|\sin x - \sin y| = |\cos \xi| \, |x - y|$ với một $\xi$ nào đó nằm giữa $x$ và $y$, và $|\cos \xi| < 1$ trừ khi $\xi = 0$. Vậy $|\sin x - \sin y| < |x - y|$ với $x \ne y$, và các bước lặp hội tụ về điểm bất động $0$. Vì $\sin'(0) = 1$, hàm sin không phải là một ánh xạ co của $[0, 1]$. Từ $x_0 = 1$, các giá trị $x_{10}$, $x_{100}$ và $x_{1000}$ xấp xỉ $0.463$, $0.169$ và $0.0546$. Chúng gần với $\sqrt{3/n}$, và sai số giảm như $n^{-1/2}$, chứ không như $L^n$.
:::

## Định lý Brouwer

Chương 6 đã tìm một điểm bất động của mỗi ánh xạ liên tục $f \colon [0, 1] \to [0, 1]$ bằng định lý giá trị trung gian (@ex:mcon-fixed-point). Không cần điều kiện nào về khoảng cách. Cái giá phải trả là điểm bất động có thể không duy nhất, như với ánh xạ đồng nhất, và các bước lặp có thể không tìm ra nó. Với $f(x) = 1 - x$, các bước lặp từ $x_0 = 0$ nhảy qua lại giữa $0$ và $1$, trong khi điểm bất động là $\tfrac12$.

Đoạn này là hình cầu đơn vị đóng của $\mathbb{R}$. Brouwer đã chứng minh cùng phát biểu đó trong mọi số chiều [@brouwer1911].

::: theorem thm:cmap-brouwer (Định lý điểm bất động Brouwer)
Cho $\bar B$ là hình cầu đơn vị đóng của $\mathbb{R}^n$. Mỗi ánh xạ liên tục $f \colon \bar B \to \bar B$ có một điểm bất động.
:::

Chứng minh cho $n \ge 2$ cần những công cụ mà tập sách này không xây dựng. Tập sách về tôpô, G1, chứng minh trường hợp $n = 2$ bằng nhóm cơ bản, và trường hợp tổng quát bằng đồng điều. Kết quả là một tính chất tôpô của hình cầu (@def:mcont-topological-property), nên nó đúng cho mỗi tập đồng phôi với $\bar B$, chẳng hạn một hình vuông đóng hay một tam giác đóng. Tập sách về giải tích hàm, N7, mở rộng nó cho các tập lồi compact của không gian Banach, đó là định lý Schauder, và dùng nó cho các phương trình vi phân có vế phải liên tục mà không Lipschitz.

Ba định lý của chương này trả lời những câu hỏi khác nhau. Nguyên lý ánh xạ co cho một điểm bất động duy nhất, một phương pháp và một cận sai số, dưới một điều kiện mạnh. Định lý Edelstein cho cùng các kết luận đó nhưng không có cận sai số, dưới một điều kiện yếu hơn và có thêm tính compact. Định lý Brouwer chỉ cho sự tồn tại, dưới điều kiện yếu nhất, và các chứng minh của nó không cho một phương pháp nào nhanh trong trường hợp tổng quát.

::: check chk:cmap-beyond
1. Hàm $f(x) = \sqrt{x^2 + 1}$ có thỏa mãn điều kiện của @prop:cmap-edelstein trên $[0, 10]$ không? Vì sao mệnh đề không áp dụng được?
2. Cho một ánh xạ liên tục của $[0, 1]$ vào chính nó có đúng ba điểm bất động.
3. Có phải mỗi ánh xạ liên tục của đường tròn vào chính nó đều có một điểm bất động?
:::

## Ánh xạ co trong R^n {#sec:cmap-link-n2 link=N2}

N2 đã chứng minh định lý điểm bất động cho một [[contraction|ánh xạ co]] của một tập đóng trong $\mathbb{R}^n$ (@thm:contraction-rn). Một tập đóng của $\mathbb{R}^n$ là đầy đủ, nên đây là trường hợp $X = E$ của @thm:cmap-banach, với cùng chứng minh. N2 tìm hằng số co từ một cận của đạo hàm trên một hình cầu đóng (@prop:inv-derivative-contraction), và dùng nguyên lý để chứng minh định lý hàm ngược (@thm:inverse-function). Chứng minh giải $f(x) = y$ như điểm bất động của $x \mapsto x + Df(a)^{-1} (y - f(x))$ trên một hình cầu nhỏ. Chương 11 của tập sách này lặp lại chứng minh đó cho các ánh xạ giữa các không gian Banach, với @cor:cmap-invertible-open cho nghịch đảo của đạo hàm.
