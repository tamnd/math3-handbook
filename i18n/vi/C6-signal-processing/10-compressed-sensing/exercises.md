---
title: "Bài tập"
source: content/C6-signal-processing/10-compressed-sensing/exercises.md
source_hash: "f0a17176"
translator: agent
reviewed_by: ""
---

::: exercise exr:cpsr-line {level=1}
Tìm nghiệm có chuẩn 1 nhỏ nhất của phương trình $x_1 + 2x_2 = 2$. Với ma trận $(1 \ \ 2)$, theo đuổi cơ sở khôi phục được những vectơ nào có một thành phần khác không?
:::

::: exercise exr:cpsr-delta-one {level=1}
Các cột của một ma trận có chuẩn $1$ và $1.1$. $\delta_1$ bằng bao nhiêu? Nên chia ma trận cho số nào để $\delta_1$ nhỏ nhất có thể?
:::

::: exercise exr:cpsr-supports {level=1}
Một vectơ có độ dài $256$ có thể có bao nhiêu giá gồm $8$ phần tử? Một máy tính cần bao lâu để thử hết các giá đó, với tốc độ một triệu giá mỗi giây?
:::

::: exercise exr:cpsr-net-count {level=1}
Tính cận $\big( 1 + \frac2\rho \big)^s$ của @lem:cpsr-net với $\rho = \frac14$ và $s = 2$. Với $\rho$ này, một lưới gồm các điểm cách đều trên đường tròn đơn vị cần bao nhiêu điểm?
:::

::: exercise exr:cpsr-coherence {level=2}
Chứng minh @prop:cpsr-coherence. Chứng tỏ rằng $\delta_2 = \mu$ khi các cột là vectơ đơn vị.
:::

::: exercise exr:cpsr-disjoint {level=2}
Chứng minh @lem:cpsr-disjoint. Với $\mathbb{K} = \mathbb{R}$ và các vectơ đơn vị $u, v$, dùng $4 \langle u, v \rangle = \lVert u + v \rVert^2 - \lVert u - v \rVert^2$. Sau đó đưa trường hợp phức về phần thực của tích.
:::

::: exercise exr:cpsr-net {level=2}
Chứng minh @lem:cpsr-net bằng cách so sánh các thể tích. Chứng minh dùng ở đâu việc số điểm là lớn nhất có thể?
:::

::: exercise exr:cpsr-injective {level=2}
Cho $2k \le N$. Chứng tỏ rằng một ma trận có $\delta_{2k} < 1$ cho các dữ liệu khác nhau với các vectơ $k$-thưa khác nhau. Cũng chứng tỏ rằng tính chất này đúng khi và chỉ khi $2k$ cột bất kỳ độc lập tuyến tính, và khi đó $m \ge 2k$.
:::

::: exercise exr:cpsr-prony-hand {level=2}
Thực hiện phương pháp Prony với $k = 2$ trên dữ liệu $3, 5, 9, 17$. Số tiếp theo của dãy là gì?
:::

::: exercise exr:cpsr-large-constant {level=2}
Tìm một ma trận có tính chất không gian null cấp $1$ và có $\delta_2 \ge 0.9$. Vì sao điều này không mâu thuẫn với @thm:cpsr-exact-recovery?
:::

::: exercise exr:cpsr-quotient {level=2}
Cho $A$ là một ma trận thực $m \times N$. Với $w$ trong tập giá trị của $A$, cho $\lVert w \rVert_A$ là $\lVert z \rVert_1$ nhỏ nhất với $Az = w$. Chứng tỏ rằng đây là một chuẩn trên tập giá trị.
:::

::: exercise exr:cpsr-concentration {level=3}
Chứng minh @lem:cpsr-concentration.

1. Với một biến chuẩn tắc $g$, chứng tỏ rằng $\mathbb{E} e^{\lambda g^2} = (1 - 2\lambda)^{-1/2}$ khi $\lambda < \frac12$.
2. Chặn $\mathbb{P}(\lVert Ax \rVert^2 \ge 1 + t)$ với $\lambda = \frac{t}{2(1+t)}$.
3. Chặn $\mathbb{P}(\lVert Ax \rVert^2 \le 1 - t)$ theo cùng cách đó.
:::

::: exercise exr:cpsr-prony {level=3}
Chứng minh @prop:cpsr-prony. Viết $H_n = V D V^{\mathsf T}$, trong đó $D$ là ma trận đường chéo của các thành phần khác không của $x$.
:::

::: exercise exr:cpsr-signs {level=3}
Chứng minh khẳng định thứ nhất của @prop:cpsr-signs. Cho $Z = \sum_j x_j \varepsilon_j$ với $\lVert x \rVert = 1$ và các dấu ngẫu nhiên độc lập, và cho $g$ là một biến chuẩn tắc.

1. Chứng tỏ rằng $\mathbb{E} Z^{2q} \le \mathbb{E} g^{2q}$ với $q = 0, 1, 2, \dots$ bằng cách khai triển cả hai lũy thừa, với $g$ được viết thành $\sum_j x_j g_j$. Suy ra đuôi trên.
2. Dùng $e^{-s} \le 1 - s + \frac{s^2}{2}$ với $s \ge 0$ để chứng tỏ $\mathbb{E} e^{-\lambda Z^2} \le e^{-\lambda + 3\lambda^2/2}$ với $\lambda \ge 0$. Suy ra đuôi dưới với $\lambda = \frac t3$.
:::

::: exercise exr:cpsr-stable-exact {level=3}
Cho $\delta_{2k} < \sqrt2 - 1$. Từ @thm:cpsr-stable-recovery, suy ra rằng mọi vectơ $k$-thưa $x$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$, và $A$ có tính chất không gian null cấp $k$. Sau đó chứng minh trực tiếp rằng một ma trận có tính chất này thỏa mãn $\lVert z - x \rVert_1 \le \frac{2(1 + \gamma)}{1 - \gamma} \sigma_k(x)_1$ với mọi $x$ và mọi nghiệm $z$ của theo đuổi cơ sở đối với $y = Ax$. Ở đây $\gamma < 1$ là thương $\frac{\lVert h_S \rVert_1}{\lVert h_{S^c} \rVert_1}$ lớn nhất trên mọi $h$ khác không trong không gian null và mọi $|S| \le k$.
:::

::: exercise exr:cpsr-double {level=3}
Cho $k$ chẵn và $2k \le N$. Chứng tỏ rằng $\delta_{2k} \le 4 \delta_k$. Cắt một vectơ $2k$-thưa thành bốn khối, mỗi khối có $\frac k2$ thành phần.
:::

::: exercise exr:cpsr-fourier {level=4 source=rudelsonvershynin2008}
Các hàng ngẫu nhiên của ma trận Fourier, như trong @prop:cpsr-fourier.

1. Chứng tỏ rằng $\mathbb{E} A^* A = I$ và mọi cột có chuẩn $1$.
2. Dùng bất đẳng thức Hoeffding (@thm:hoeffding) cho phần thực và phần ảo của $\langle a_i, a_j \rangle$, cùng với @prop:cpsr-coherence, để chứng tỏ rằng $m \ge 4 k^2 \delta^{-2} \log \frac{2N^2}{\eta}$ hàng cho $\delta_k \le \delta$ với xác suất ít nhất $1 - \eta$.
3. Viết một báo cáo hai trang về cách Rudelson và Vershynin thay $k^2$ bằng $k$ nhân với một lũy thừa của lôgarit.
:::

::: exercise exr:cpsr-polytopes {level=4 source=donohotanner2009}
Cho $C = \{x \in \mathbb{R}^N : \lVert x \rVert_1 \le 1\}$, và cho $A$ là một ma trận thực $m \times N$.

1. Cho $x$ là $k$-thưa với $\lVert x \rVert_1 = 1$. Chứng tỏ rằng $x$ là một nghiệm của theo đuổi cơ sở đối với $y = Ax$ khi và chỉ khi $Ax$ là một điểm biên của tập lồi $AC$, xét trong tập giá trị của $A$.
2. $C$ có bao nhiêu mặt có $k$ đỉnh? Giả sử $m$ cột bất kỳ độc lập tuyến tính, và mỗi siêu phẳng không đi qua $0$ chứa nhiều nhất $m$ trong các điểm $\pm a_1, \dots, \pm a_N$. Giải thích vì sao tỉ lệ các cặp gồm một giá và một bộ dấu được khôi phục là thương của hai số đếm các mặt.
3. Viết báo cáo về cách Donoho và Tanner tìm đường biên khi $N$ lớn.
:::

::: exercise exr:cpsr-sharp {level=4 source=caizhang2014}
$\delta_{2k}$ có thể lớn đến đâu?

1. Cho $h = \frac{1}{\sqrt6} (2, 1, 1)$, cho $P = I - hh^{\mathsf T}$, và cho $A = cP$ với $c > 0$. Chứng tỏ rằng theo đuổi cơ sở không khôi phục $e_1$ như nghiệm duy nhất.
2. Tìm trị riêng nhỏ nhất và trị riêng lớn nhất của $P_S^{\mathsf T} P_S$ trên mọi $S$ có hai phần tử. Chọn $c$ sao cho $\delta_2$ nhỏ nhất có thể, và chứng tỏ rằng khi đó $\delta_2 = \frac57$.
3. Viết báo cáo về các ma trận mà Cai và Zhang dùng để chứng tỏ rằng $\frac{1}{\sqrt2}$ là hằng số tốt nhất.
:::

::: exercise exr:cpsr-compute {level=2 compute=true}
Làm lại thí nghiệm của @fig:cpsr-experiment với $k = 4$, $8$ và $16$, với $N = 256$ và $200$ cặp. Với mỗi $k$, tìm số chẵn $m$ nhỏ nhất mà tại đó ít nhất một nửa số vectơ được khôi phục. So sánh nó với $k \log \frac{eN}{k}$.
:::

::: exercise exr:cpsr-lean {level=2 lean=true}
Cho $t_1, \dots, t_4$ là các số thực khác nhau từng đôi. Chứng minh trong Lean rằng ma trận $4 \times 4$ có các phần tử $t_i^{\,j}$, $0 \le j \le 3$, có định thức khác không. Điều này nói gì về một ma trận có các cột $(1, t_i, t_i^2, t_i^3)$ và các vectơ $2$-thưa?
:::

::: lean exr:cpsr-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao có thể lưu một bức ảnh chụp bằng ít con số, và vì sao việc ta cũng có thể đo nó bằng ít con số lại đáng ngạc nhiên.
- Thảo luận với nhóm của bạn: một bác sĩ hỏi bức ảnh từ một lần chụp ngắn có đúng không. Phần nào trong câu trả lời của bạn là định lý, và phần nào là kinh nghiệm?
- Dạy cho ai đó chứng minh của @thm:cpsr-exact-recovery bằng một hình vẽ các khối. Vì sao ta so sánh mỗi khối với khối đứng trước nó?
- Dự án: giấu một vectơ có độ dài $100$ với $5$ thành phần khác không trong $m$ tổng ngẫu nhiên, và đưa các tổng này cho một người bạn cùng làm có chương trình giải quy hoạch tuyến tính. $m$ có thể nhỏ đến đâu trước khi người bạn ấy thất bại?
