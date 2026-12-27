---
title: "Bài tập"
source: content/C7-combinatorial-optimization/11-semidefinite/exercises.md
source_hash: "0a837575"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdpr-two-vertices {level=1}
Một đồ thị có hai đỉnh và một cạnh với trọng số thực $w$. Viết @eq:sdpr-cut-program với một số duy nhất $s = v_1 \cdot v_2$, và giải nó với $w > 0$ và với $w < 0$. Trong cả hai trường hợp, giá trị có phải là trọng số của một lát cắt không?
:::

::: exercise exr:sdpr-bipartite {level=1}
Cho $G$ là một đồ thị hai phía liên thông có các trọng số $w > 0$ trên mọi cạnh. Tìm giá trị của bài toán quy hoạch và mọi nghiệm tối ưu của nó.
:::

::: exercise exr:sdpr-right-angle {level=1}
1. Một đường thẳng ngẫu nhiên tách hai vectơ trong mặt phẳng có góc 90 độ. Xác suất là bao nhiêu?
2. Ba vectơ trong $\mathbb{R}^3$ đôi một trực giao. Số cặp kỳ vọng mà một mặt phẳng ngẫu nhiên tách là bao nhiêu?
3. Xác suất để cả ba ở cùng một phía là bao nhiêu?
:::

::: exercise exr:sdpr-three-by-three {level=1}
Ma trận nào trong hai ma trận sau là bảng các tích trong của các vectơ đơn vị? Nếu câu trả lời là có, hãy đưa ra các vectơ trong ít chiều nhất có thể.
$$ \begin{bmatrix} 1 & 0 & 0.8 \\ 0 & 1 & 0.6 \\ 0.8 & 0.6 & 1 \end{bmatrix} , \qquad \begin{bmatrix} 1 & 0.9 & 0.9 \\ 0.9 & 1 & 0.1 \\ 0.9 & 0.1 & 1 \end{bmatrix} $$
:::

::: exercise exr:sdpr-complete {level=2}
Cho $n \ge 2$, và cho mọi trọng số của đồ thị đầy đủ $K_n$ bằng 1. Chứng tỏ rằng $\operatorname{sdp}(K_n) = \frac{n^2}{4}$, và so sánh với lát cắt lớn nhất. Hãy bắt đầu với bình phương độ dài của $v_1 + \dots + v_n$.
:::

::: exercise exr:sdpr-directed {level=2}
Các cung của một đồ thị có hướng có các trọng số $w \ge 0$. Ta tìm một tập đỉnh $U$ sao cho các cung từ $U$ đến $V \setminus U$ có tổng trọng số lớn nhất.

1. Dùng một vectơ $v_0$ cho “trong $U$” và viết một bài toán quy hoạch vectơ. Một cung từ $i$ đến $j$ được tính là bao nhiêu?
2. Tìm giá trị tối ưu và giá trị của bài toán quy hoạch cho chu trình có hướng với ba đỉnh.
3. Với một cung từ $i$ đến $j$, cho $v_0 \cdot v_i = \frac12$ và $v_0 \cdot v_j = v_i \cdot v_j = -\frac12$. Chứng tỏ rằng có các vectơ như vậy. So sánh giá trị mà bài toán quy hoạch gán cho cung này với xác suất để mặt phẳng ngẫu nhiên đưa $i$ vào $U$ và không đưa $j$ vào. Điều này nói gì về chứng minh của @thm:sdpr-max-2sat cho bài toán này?
:::

::: exercise exr:sdpr-triangles {level=2}
Đặt $x_{ij} = v_i \cdot v_j$. Thêm vào @eq:sdpr-cut-program, với mọi ba đỉnh đôi một khác nhau $i, j, k$, các *bất đẳng thức tam giác* $x_{ij} + x_{jk} + x_{ik} \ge -1$ và $x_{ij} - x_{jk} - x_{ik} \ge -1$.

1. Chứng tỏ rằng các dấu thỏa mãn chúng, nên bài toán quy hoạch vẫn là một bài toán nới lỏng.
2. Chứng tỏ rằng với chu trình có năm đỉnh, giá trị bây giờ là 4.
3. Nghiệm vectơ với các góc 144 độ có thỏa mãn chúng không?
:::

::: exercise exr:sdpr-half {level=2}
Cho $w \ge 0$, gọi $W$ là tổng trọng số, và cho $n \ge 2$.

1. Làm tròn $n$ vectơ đơn vị trực giao bằng một mặt phẳng ngẫu nhiên. Kết luận rằng có một lát cắt có trọng số ít nhất $\frac12 W$.
2. Dùng $n$ vectơ đơn vị có các tích trong $-\frac{1}{n-1}$ để chứng tỏ rằng $\operatorname{opt} \ge \bigl( \frac12 + \frac{1}{\pi (n-1)} \bigr) W$. Vì sao có các vectơ như vậy?
:::

::: exercise exr:sdpr-corners {level=2}
Cho $K$ là vật thể của @fig:sdpr-elliptope. Ta tìm các [[extreme-point|điểm cực biên]] của nó (@def:cvxs-extreme-point). Chứng tỏ rằng:

1. bốn ma trận của các cách chia là các điểm cực biên;
2. một ma trận hạng 2 trong $K$ không có phần tử 1 hoặc $-1$ nào ở ngoài đường chéo là một điểm cực biên;
3. không có điểm cực biên nào khác.
:::

::: exercise exr:sdpr-near-bipartite {level=2}
Cho $w \ge 0$ có tổng trọng số $W > 0$, và giả sử $\operatorname{sdp}(G, w) = (1 - x) W$ với một $x \ge 0$ nhỏ.

1. Chứng tỏ rằng xác suất để mặt phẳng ngẫu nhiên không tách một cạnh có góc $\theta$ nhiều nhất là $\sqrt{q}$, trong đó $q = \frac12 (1 + \cos\theta)$ là phần mà bài toán quy hoạch mất trên cạnh này.
2. Chứng tỏ rằng trọng số kỳ vọng của lát cắt ít nhất là $(1 - \sqrt x) W$.
3. So sánh phần mất của bài toán quy hoạch và phần mất của lát cắt lớn nhất với các chu trình lẻ dài. Căn bậc hai có cần thiết không?
:::

::: exercise exr:sdpr-dimension {level=2}
1. Chứng tỏ rằng một đồ thị có một phép tô màu vectơ với ba màu trong $\mathbb{R}^1$ khi và chỉ khi nó là đồ thị hai phía.
2. Chứng tỏ rằng nó có một phép tô như vậy trong $\mathbb{R}^2$ khi và chỉ khi nó có một cách tô ba màu.
3. Tìm số chiều nhỏ nhất cho tam giác, cho đồ thị Petersen và cho đồ thị Grötzsch.
:::

::: exercise exr:sdpr-exactly-two {level=2}
Mọi mệnh đề tuyển của một công thức có đúng hai literal, và các trọng số $w \ge 0$ có tổng $W$.

1. Một đồng xu cân đối cho trọng số kỳ vọng nào? Mô tả một thuật toán không dùng đồng xu mà luôn đạt được nó.
2. Đưa ra một công thức mà không cách chọn giá trị chân lý nào cho kết quả tốt hơn.
:::

::: exercise exr:sdpr-derandomize {level=3 source=mahajanramesh1999}
Ta thay mặt phẳng ngẫu nhiên bằng một phép tính. Cho $w \ge 0$ với $W > 0$, cho $v_1, \dots, v_n \in \mathbb{R}^r$ là một nghiệm tối ưu của @eq:sdpr-cut-program, và cho $0 < \delta < 1$ cố định. Ta đếm các phép toán với số thực. Đặt $k = \lceil 18 / \delta^2 \rceil$, và gọi $p$ là số nguyên tố lẻ nhỏ nhất có $p \ge kr$.

1. Với $a, b, c, d \in \{0, \dots, p-1\}$, đặt $h(x) = a + bx + cx^2 + dx^3$ theo môđun $p$ và $\sigma(x) = \kappa \, \bigl( h(x) - \frac{p-1}{2} \bigr)$ với $\kappa = \sqrt{12 / (p^2 - 1)}$. Nếu $a, b, c, d$ là ngẫu nhiên, chứng tỏ rằng các $\sigma(x)$ với bốn $x \in \{0, \dots, p-1\}$ khác nhau là độc lập, và $\mathbb{E}[\sigma] = 0$, $\mathbb{E}[\sigma^2] = 1$, $\mathbb{E}[\sigma^4] \le 3$.
2. Viết $kr$ giá trị $\sigma(x)$ khác nhau vào một ma trận $S$ cỡ $k \times r$, và đặt $u_i = \frac{1}{\sqrt k} S v_i \in \mathbb{R}^k$. Chứng tỏ rằng $\mathbb{E} \bigl[ (u_i \cdot u_j - v_i \cdot v_j)^2 \bigr] \le \frac2k$, cả với $i = j$.
3. Gọi $\hat u_i$ là vectơ đơn vị theo hướng của $u_i$, và là một vectơ đơn vị bất kỳ nếu $u_i = 0$. Chứng tỏ rằng với một cách chọn $a, b, c, d$ nào đó, các vectơ $\hat u_i$ có giá trị ít nhất là $(1 - \delta) \operatorname{sdp}(G, w)$.
4. Chứng tỏ rằng các mặt phẳng qua 0 trong $\mathbb{R}^k$ không chứa vectơ $\hat u_i$ nào chia chúng theo nhiều nhất $2n^{k-1}$ cách. Sau đó chứng tỏ rằng có thể tìm mọi cách này trong thời gian đa thức với $k$ cố định.
5. Kết luận: với $\delta$ cố định, một thuật toán đa thức không dùng ngẫu nhiên tìm được từ $v_1, \dots, v_n$ một lát cắt có trọng số ít nhất là $(1 - \delta) \, \alpha_{\mathrm{GW}} \operatorname{sdp}(G, w)$.
:::

::: exercise exr:sdpr-clusters {level=3 source=charikarguruswamiwirth2005}
Với hai bức ảnh $i$ và $j$ bất kỳ của một bộ sưu tập, có các số $p_{ij} \ge 0$ cho “cùng một người” và $m_{ij} \ge 0$ cho “những người khác nhau”. Ta xếp các bức ảnh vào một số nhóm tùy ý. Ta được lợi ích $p_{ij}$ nếu $i$ và $j$ ở trong cùng một nhóm, và lợi ích $m_{ij}$ nếu không.

1. Chứng tỏ rằng bài toán quy hoạch sau là một bài toán nới lỏng: cực đại hóa $\sum_{i < j} \bigl( p_{ij} \, v_i \cdot v_j + m_{ij} (1 - v_i \cdot v_j) \bigr)$ với các vectơ đơn vị có $v_i \cdot v_j \ge 0$.
2. Làm tròn bằng hai mặt phẳng ngẫu nhiên độc lập, tạo ra nhiều nhất bốn nhóm. Xác suất để $i$ và $j$ ở trong cùng một nhóm là bao nhiêu?
3. Chứng tỏ rằng lợi ích kỳ vọng ít nhất bằng $\frac34$ giá trị của bài toán quy hoạch. Với $s = \theta / \pi$, bạn cần hai bất đẳng thức trên $[0, \frac12]$, một cho một hàm lồi và một cho một hàm lõm.
:::

::: exercise exr:sdpr-clebsch {level=3}
Các đỉnh của đồ thị Clebsch bậc 5 là 16 từ gồm bốn bit. Hai từ được nối nếu chúng khác nhau ở đúng một vị trí hoặc ở cả bốn vị trí.

1. Với một từ $a$, gọi $z_a$ là vectơ có tọa độ $(-1)^{a_1 x_1 + \dots + a_4 x_4}$ tại từ $x$. Chứng tỏ rằng 16 vectơ $z_a$ là các vectơ riêng của ma trận Laplace, và tìm mọi trị riêng.
2. Tìm giá trị của bài toán quy hoạch và lát cắt lớn nhất.
3. Nghiệm $X = \frac nk P$ trong chứng minh của @prop:sdpr-eigenvalue-bound có tích trong $-\frac35$ cho mỗi cạnh. Một mặt phẳng ngẫu nhiên cho gì với nghiệm này? So sánh với phần 2.
:::

::: exercise exr:sdpr-two-over-pi {level=4 source=alonnaor2006}
Ta chứng tỏ rằng tỉ số $\frac2\pi$ của @thm:sdpr-nesterov là tốt nhất có thể với phép làm tròn bằng siêu phẳng ngẫu nhiên. Cho $d \ge 2$ và $N = 2^d$. Gọi $v_1, \dots, v_N$ là $N$ vectơ có các tọa độ $\pm \frac{1}{\sqrt d}$ trong $\mathbb{R}^d$, và gọi $A$ là ma trận cỡ $N \times N$ với $a_{ij} = \frac{1}{N^2} \, v_i \cdot v_j$.

1. Chứng tỏ rằng $A \succeq 0$ và $\sum_i v_i v_i^{\mathsf T} = \frac Nd I$.
2. Với các vectơ đơn vị $u_1, \dots, u_N$, đặt $M = \frac1N \sum_i u_i v_i^{\mathsf T}$. Chứng tỏ rằng $\sum_{i,j} a_{ij} \, u_i \cdot u_j = \sum_{k,l} M_{kl}^2$. Sau đó viết số này thành $\frac1N \sum_i u_i \cdot M v_i$, và chứng tỏ rằng nó nhiều nhất là $\frac1d$. Kết luận rằng $u_i = v_i$ là một nghiệm tối ưu.
3. Đặt $T = v_i \cdot v_j$ với một $i$ cố định và một $j$ ngẫu nhiên. Chứng tỏ rằng $\mathbb{E}[T^2] = \frac1d$ và $\mathbb{E}[T^4] \le \frac{3}{d^2}$.
4. Chứng tỏ rằng $t \arcsin t \le t^2 + (\frac\pi2 - 1) t^4$ với $-1 \le t \le 1$.
5. Chứng tỏ rằng phép làm tròn bằng siêu phẳng ngẫu nhiên của $v_1, \dots, v_N$ cho một giá trị kỳ vọng nhiều nhất là $\frac2\pi \bigl( 1 + \frac2d \bigr) \frac1d$. Từ đó suy ra gì cho tỉ số?
6. Tìm các dấu có giá trị $\frac1d$. Chúng nói gì về bài toán quy hoạch và về phép làm tròn?
:::

::: exercise exr:sdpr-cubic {level=2 compute=true}
Tạo các đồ thị ngẫu nhiên có 10, 20 và 50 đỉnh bậc 3, mười đồ thị cho mỗi cỡ. Giải bài toán quy hoạch bằng các bước theo hàng, tính một chứng chỉ, và cắt bằng 100 mặt phẳng ngẫu nhiên. Lát cắt tốt nhất chia cho cận thì lớn đến mức nào? So sánh trung bình trên các mặt phẳng riêng lẻ với $\alpha_{\mathrm{GW}}$.
:::

::: exercise exr:sdpr-lean-gram {level=2 lean=true}
Cho $v_1, \dots, v_n$ là các vectơ trong không gian Euclid $\mathbb{R}^d$. Chứng minh bằng Lean rằng ma trận có các phần tử $v_i \cdot v_j$ nửa xác định dương, dựa vào việc giá trị của dạng toàn phương của nó là bình phương của một độ dài. Sau đó tìm phát biểu này trong Mathlib.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ năm mũi tên với các góc 144 độ, và để một người bạn đặt một cái thước qua tâm theo hướng bất kỳ. Vì sao nó luôn tách bốn cặp ngồi cạnh nhau?
- Một công ty nói rằng lát cắt của họ có 97 phần trăm của giá trị tối ưu. Bạn sẽ hỏi hai con số nào, và làm sao bạn kiểm tra được chúng?
- Mặt phẳng ngẫu nhiên không biết đồ thị. Thông tin về đồ thị nằm ở đâu?
- Dự án: Hỏi mười người bạn xem ai không nên ngồi cùng bàn với ai, với các trọng số từ 1 đến 5. Tìm một cách chia tốt và một cận bằng chương trình của chương này.
