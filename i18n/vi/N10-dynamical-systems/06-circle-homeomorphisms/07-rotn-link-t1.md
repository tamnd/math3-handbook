---
title: "Liên kết: dòng trên mặt xuyến và liên phân số"
source: content/N10-dynamical-systems/06-circle-homeomorphisms/07-rotn-link-t1.md
source_hash: ""
translator: agent
reviewed_by: ""
---

Mục này quay lại câu hỏi của Poincaré về các dòng trên mặt xuyến, và tìm các lần trở về gần nhất của một phép quay vô tỉ từ liên phân số của số quay, như trong T1. Các chương sau không phụ thuộc vào nó.

## Dòng trên mặt xuyến {#sec:rotn-torus-flows link=T1}

Cho $v(x, y)$ là một hàm $C^1$ có chu kỳ $1$ theo $x$ và theo $y$, và xét hệ $x' = 1$, $y' = v(x, y)$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$. Một nghiệm với $x(0) = 0$ có $x(t) = t$, và $y(t)$ là nghiệm của $y' = v(t, y)$. Gọi $F(s)$ là giá trị tại $t = 1$ của nghiệm có $y(0) = s$. Khi đó $F$ là phép nâng của ánh xạ trở về lên đường tròn $\{ x = 0 \}$. Nó liên tục và tăng, vì các nghiệm không thể cắt nhau, và $F(s + 1) = F(s) + 1$, vì $y + 1$ là một nghiệm mỗi khi $y$ là nghiệm. Vậy $F$ là phép nâng của một đồng phôi đường tròn, như ánh xạ Prüfer của @sec:rotn-homeomorphisms, và thật ra là của một vi phôi $C^1$. Số quay của nó là hệ số góc trung bình của các quỹ đạo,
$$ \rho(F) = \lim_{t \to \infty} \frac{y(t)}{t} . $$
Theo @thm:rotn-rational, mặt xuyến chứa một quỹ đạo đóng khi $\rho$ hữu tỉ, và theo định lý Denjoy mọi quỹ đạo đều trù mật khi $\rho$ vô tỉ và $v$ thuộc lớp $C^2$. Điều này trả lời câu hỏi của Poincaré, câu hỏi đã mở đầu lĩnh vực này [@poincare1885; @denjoy1932].

Trường hợp đơn giản nhất là dòng tuyến tính với $v = \alpha$ là hằng số. Ánh xạ trở về của nó là phép quay $R_\alpha$, như trong @sec:orb-flows-maps. @fig:rotn-torus-flow cho thấy một quỹ đạo và các lần nó cắt mặt cắt.

::: figure fig:rotn-torus-flow {fig=n10-rotn-torus-flow panels=2 width=1.0}
Dòng tuyến tính $x' = 1$, $y' = \alpha$ trên mặt xuyến, vẽ trên hình vuông đơn vị với các cạnh đối diện được dán lại, với tỉ số vàng $\alpha = (\sqrt5 - 1)/2$. (a) Quỹ đạo của $(0, 0)$ với $0 \le t \le 8$; nó cắt cạnh trái tại các điểm $y_n = n\alpha \bmod 1$. (b) Các điểm $y_0, \ldots, y_8$ của mặt cắt, những bước đầu của một quỹ đạo của $R_\alpha$; các lần trở về gần nhất tới $y_0 = 0$ xảy ra tại $n = 1, 2, 3, 5, 8$.
:::

## Các lần trở về gần nhất và các phân số hội tụ

Cho $\rho$ vô tỉ, với liên phân số $\rho = [a_0; a_1, a_2, \ldots]$ của @def:cfr-continued-fraction và các phân số hội tụ $p_k/q_k$ của @def:cfr-convergent. Một thời điểm trở về gần nhất của $\rho$ đã được định nghĩa trong @sec:rotn-denjoy: một số $q \ge 1$ với $\| q\rho \| < \| j\rho \|$ với $1 \le j < q$. Liên phân số liệt kê chúng.

::: proposition prop:rotn-closest-returns (Các lần trở về gần nhất là mẫu số của các phân số hội tụ)
Cho $\rho$ vô tỉ, với các phân số hội tụ $p_k/q_k$.

1. Mọi mẫu số $q_k$ với $k \ge 1$ đều là một thời điểm trở về gần nhất của $\rho$, và $\| q_k \rho \| = |q_k \rho - p_k|$.
2. Mọi thời điểm trở về gần nhất $q \ge 2$ đều là một trong các $q_k$.
3. Các hiệu $q_k \rho - p_k$ đổi dấu luân phiên, nên các lần trở về gần nhất của quỹ đạo của $0$ dưới $R_\rho$ lần lượt tiến lại gần $0$ từ hai phía.
:::

::: proof
1. Cho $k \ge 1$ và $1 \le j < q_k$. Với mọi số nguyên $p$, phân số $p/j$ khác $p_k/q_k$, vì $p_k/q_k$ tối giản và $j < q_k$. @thm:cfr-best-approximation, áp dụng với $n = k$, cho $|j\rho - p| > |q_k\rho - p_k|$ với mọi $p$, nên $\| j\rho \| > |q_k \rho - p_k|$. Theo @thm:cfr-error, $|q_k\rho - p_k| < 1/q_{k+1} \le \frac12$ với $k \ge 1$, nên số này bằng $\| q_k\rho \|$.
2. Đây là phát biểu rằng mọi xấp xỉ tốt nhất đều là một phân số hội tụ, @exr:cfr-best-converse của T1, nói bằng ngôn ngữ của đường tròn.
3. Theo @thm:cfr-error, $\rho - p_k/q_k$ có dấu của $(-1)^k$.
:::

Với tỉ số vàng mọi thương riêng đều bằng $1$, và các $q_k$ là các số Fibonacci. Với $\sqrt2 = [1; 2, 2, 2, \ldots]$ chúng là $1, 2, 5, 12, 29, 70, \ldots$. Hàm `ClosestReturns` của gói `rotation` tìm trực tiếp các lần trở về gần nhất của một quỹ đạo và kiểm tra cả hai danh sách. Một thương riêng lớn $a_{k+1}$ có nghĩa là một lần chờ lâu từ $q_k$ tới $q_{k+1} = a_{k+1} q_k + q_{k-1}$, và một lần trở về rất gần tại $q_k$, vì $\| q_k \rho \| < 1/q_{k+1}$. Vậy các số $\rho$ có các thương riêng bị chặn, như tỉ số vàng, là những số mà các số hữu tỉ xấp xỉ kém nhất, và các quỹ đạo của $R_\rho$ trải ra đều nhất. Đây là các số trong các định lý của Arnold và Herman về phép liên hợp trơn.

## Định lý ba khoảng cách

Các điểm $0, \rho, 2\rho, \ldots, (N - 1)\rho$ cắt đường tròn thành $N$ cung. Các lần trở về gần nhất kiểm soát độ dài của chúng, và kết quả này do Steinhaus phỏng đoán và được Vera Sós, Stanisław Świerczkowski và những người khác chứng minh vào cuối những năm 1950 [@swierczkowski1958].

::: proposition prop:rotn-three-distance (Định lý ba khoảng cách)
Với mọi số thực $\rho$ và mọi $N \ge 1$, các điểm $j\rho \bmod 1$, $0 \le j < N$, cắt đường tròn thành các cung có nhiều nhất ba độ dài khác nhau. Khi có ba độ dài, độ dài lớn nhất bằng tổng của hai độ dài kia.
:::

Ta không chứng minh nó ở đây. Độ dài ngắn nhất dễ tìm: hai trong các điểm khác nhau $d\rho$ với $1 \le d < N$. Vậy cung ngắn nhất có độ dài $\| q\rho \|$ với $q$ là thời điểm trở về gần nhất lớn nhất nhỏ hơn $N$, và đó là một $q_k$ theo @prop:rotn-closest-returns. @exr:rotn-three-gaps tính các độ dài khác với $\rho = \sqrt2 - 1$ và $N$ nhỏ. @fig:rotn-three-distance vẽ các độ dài với tỉ số vàng. Hàm `Gaps` của gói `rotation` tính chúng, và phép kiểm thử của nó kiểm tra định lý với $N \le 400$.

::: figure fig:rotn-three-distance {fig=n10-rotn-three-distance panels=1 width=0.8}
Độ dài của các cung bị cắt ra bởi các điểm $j\alpha \bmod 1$, $0 \le j < N$, với tỉ số vàng $\alpha = (\sqrt5 - 1)/2$ và $2 \le N \le 40$, trên thang logarit. Với mỗi $N$ có nhiều nhất ba độ dài, và có đúng hai độ dài khi và chỉ khi $N$ là một số Fibonacci $2, 3, 5, 8, 13, 21, 34$. Mọi độ dài đều là lũy thừa $\alpha^j$ của $\alpha$.
:::

::: check chk:rotn-link-t1
1. Tìm năm thời điểm trở về gần nhất đầu tiên của $\rho = \sqrt3 - 1 = [0; 1, 2, 1, 2, \ldots]$.
2. Dòng $x' = 1$, $y' = \frac25$ trên mặt xuyến có các quỹ đạo đóng. Mỗi quỹ đạo quấn bao nhiêu vòng theo hướng $x$ trước khi đóng lại?
3. Các điểm $0, \frac13, \frac23$ cắt đường tròn thành các cung có bao nhiêu độ dài khác nhau?
:::
