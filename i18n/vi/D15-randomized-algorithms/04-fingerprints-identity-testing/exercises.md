---
title: "Bài tập"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/exercises.md
source_hash: "0f7dcf1e"
translator: agent
reviewed_by: ""
---

::: exercise exr:fing-freivalds-two {level=1}
Cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ và $C = \begin{pmatrix} 2 & 3 \\ 4 & 6 \end{pmatrix}$. Chạy phép kiểm tra của @alg:fing-freivalds với cả bốn vectơ $r \in \{0, 1\}^2$. Với những $r$ nào thì nó bác bỏ? So sánh tỷ lệ các vectơ bác bỏ với @thm:fing-freivalds.
:::

::: exercise exr:fing-freivalds-sharp {level=1}
Cho $AB$ và $C$ khác nhau ở đúng một phần tử. Chứng minh rằng phép kiểm tra của @alg:fing-freivalds, với $r$ phân phối đều trong $\{0, 1\}^n$, chấp nhận với xác suất đúng bằng $\frac{1}{2}$. Vậy cận của @thm:fing-freivalds không thể cải thiện được với các vectơ có các tọa độ $0$ và $1$.
:::

::: exercise exr:fing-ten-seven {level=1}
Tính dấu vân tay của xâu $10110$ tại điểm $3$ theo môđun $7$ bằng quy tắc Horner, như trong mã của @sec:fing-fingerprints. Tìm một xâu khác gồm $5$ bit có cùng dấu vân tay tại điểm này.
:::

::: exercise exr:fing-edmonds-c6 {level=1}
Cho $G$ là chu trình có độ dài $6$ với các cạnh $u_1 v_1$, $u_1 v_3$, $u_2 v_1$, $u_2 v_2$, $u_3 v_2$, $u_3 v_3$. Viết ma trận Edmonds của nó và $\det E(G)$. Định thức khi mọi giá trị là $1$ có khác $0$ không? Giải thích vì sao điều này không mâu thuẫn với @pit:fing-all-ones.
:::

::: exercise exr:fing-fooling-le {level=1}
Cho $\mathrm{LE}(x, y) = 1$ nếu $x \le y$, xem như các số viết bằng $3$ bit, và bằng $0$ nếu không. Tìm một tập đánh lừa gồm $8$ cặp cho $\mathrm{LE}$, theo nghĩa của chứng minh @prop:fing-equality-lower. Kết luận rằng mọi giao thức tất định cho $\mathrm{LE}$ trên $3$ bit tốn ít nhất $4$ bit.
:::

::: exercise exr:fing-freivalds-k {level=2}
Cho $A$, $B$ và $C$ có các phần tử nguyên, và thay đổi @alg:fing-freivalds để mỗi $r_j$ phân phối đều trong $\{1, \dots, k\}$. Chứng minh rằng phép kiểm tra chấp nhận một $C$ sai với xác suất nhiều nhất $\frac{1}{k}$.
:::

::: exercise exr:fing-multisets {level=2}
Alice có một danh sách $a_1, \dots, a_n$ và Bob có một danh sách $b_1, \dots, b_n$ các số từ $\{1, \dots, U\}$. Họ muốn biết hai danh sách có giống nhau không, không kể thứ tự. Cho $p > U$ là một số nguyên tố, và so sánh $\prod_i (r - a_i)$ với $\prod_i (r - b_i)$ theo môđun $p$ với một $r \in \mathbb{F}_p$ ngẫu nhiên. Chứng minh rằng phép kiểm tra không bao giờ sai khi hai danh sách giống nhau không kể thứ tự, và nếu không thì nó sai với xác suất nhiều nhất $(n - 1)/p$.
:::

::: exercise exr:fing-double-exponent {level=2}

1. Hãy nêu một mạch cỡ $s$ theo một biến có đa thức bậc đúng bằng $2^{s-1}$.
2. Hãy nêu một mạch cỡ $s \ge 2$ không có biến có giá trị là $2^{2^{s-2}}$. Số này có bao nhiêu bit?
3. Tính giá trị của mạch của bạn trong phần 2 với $s = 6$ theo môđun $7$, từng cổng một.
:::

::: exercise exr:fing-singletons {level=2}
Cho $\mathcal{F}$ là họ gồm $m \ge 2$ tập $\{1\}, \dots, \{m\}$, với các trọng số phân phối đều trong $\{1, \dots, N\}$ và $N \ge m$.

1. Chứng minh rằng trọng số nhỏ nhất chỉ đạt được ở một phần tử với xác suất $\frac{m}{N^m} \sum_{k=1}^{N-1} k^{m-1}$.
2. Dùng tính lồi của $x \mapsto x^{m-1}$ để chứng minh rằng xác suất này nằm giữa $1 - \frac{m}{2N}$ và $\bigl(1 - \frac{1}{2N}\bigr)^m$.
3. Chứng minh rằng xác suất hòa nằm giữa $\frac{3m}{8N}$ và $\frac{m}{2N}$. So sánh với @thm:fing-isolation.
:::

::: exercise exr:fing-mvv-exercise {level=2}
Lấy $K_{3,3}$ với các trọng số $w = \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \\ 2 & 3 & 1 \end{pmatrix}$. Tìm trọng số của sáu cặp ghép hoàn hảo, $\det B$ và $W$. Tính chín định thức con, và chạy dòng 5 của @alg:fing-mvv. Nó có tìm được cặp ghép có trọng số nhỏ nhất không?
:::

::: exercise exr:fing-compute {level=2 compute=true}
Viết một chương trình đếm các vectơ trọng số $w \in \{1, \dots, N\}^9$ mà với chúng $K_{3,3}$ có đúng một cặp ghép hoàn hảo có trọng số nhỏ nhất, với $N = 9$, $18$ và $36$. Cho các tỷ lệ chính xác và so sánh chúng với cận $1 - 9/N$ của @thm:fing-isolation. Một vòng lặp qua cả $N^9$ vectơ là quá chậm với $N = 36$; hãy tìm một đường tắt.
:::

::: exercise exr:fing-three-matrices {level=2}
Hãy đưa ra một phép kiểm tra theo kiểu của @alg:fing-freivalds để kiểm tra $ABC = D$ với các ma trận $n \times n$ trong $O(n^2)$ bước. Chứng minh rằng nó chấp nhận một $D$ sai với xác suất nhiều nhất $\frac{1}{2}$.
:::

::: exercise exr:fing-tutte-mvv {level=3}
Cho $G$ là một đồ thị với các đỉnh $1, \dots, n$ và các trọng số nguyên dương $w(ij)$ trên các cạnh, có đúng một cặp ghép hoàn hảo $M$ có trọng số nhỏ nhất $W$. Cho $B$ là ma trận Tutte của $G$ với $2^{w(ij)}$ thay cho $x_{ij}$. Chứng minh rằng $2^{2W}$ là lũy thừa lớn nhất của $2$ là ước của $\det B$. Hãy dùng các bước sau.

1. Một hoán vị $\sigma$ cho một số hạng khác không trong @eq:det-formula chỉ khi mỗi chu trình của nó đi theo các cạnh của $G$. Một chu trình có độ dài $2$ dùng một cạnh hai lần.
2. Cho $\sigma$ có một chu trình có độ dài lẻ, và đảo chiều chu trình đầu tiên như vậy, theo thứ tự của đỉnh nhỏ nhất của nó. Chứng minh rằng điều này cho một hoán vị có cùng dấu và có tích đối nhau. Vậy các số hạng này triệt tiêu nhau từng đôi một.
3. Một hoán vị chỉ có các chu trình có độ dài chẵn tách thành hai cặp ghép hoàn hảo $M_1$ và $M_2$, và số hạng của nó là $\pm 2^{w(M_1) + w(M_2)}$.
4. Chỉ có hoán vị gồm các $2$-chu trình của $M$ cho số mũ $2W$.
:::

::: exercise exr:fing-less-equal {level=3}
Alice có một số $x$ và Bob có một số $y$, cả hai có $n \ge 2$ bit. Hãy đưa ra một giao thức ngẫu nhiên hóa quyết định $x \le y$ có đúng không với $O(\log^2 n)$ bit và sai số nhiều nhất $\frac{1}{3}$. Gợi ý: tìm tiền tố chung dài nhất bằng tìm kiếm nhị phân, và kiểm tra mỗi tiền tố bằng một dấu vân tay theo môđun một số nguyên tố $p$ với $n^3 < p \le 2n^3$. Cho biết số vòng và số bit với $n = 10^6$.
:::

::: exercise exr:fing-private-coins {level=3}
Trong một giao thức với đồng xu riêng, Alice và Bob mỗi người có các bit ngẫu nhiên của riêng mình, và người kia không thấy được chúng. Cho một giao thức như vậy tính $\mathrm{EQ}$ trên $n$ bit với chi phí $c$ và sai số nhiều nhất $\frac{1}{3}$ trên mọi đầu vào. Chứng minh rằng $c \ge \frac{1}{2} \log_2 n$ với $n \ge 256$. Hãy dùng các bước sau.

1. Với một lá $\ell$, xác suất để lần chạy trên $(x, y)$ kết thúc ở $\ell$ là $a_\ell(x) \, b_\ell(y)$, trong đó $a_\ell$ chỉ phụ thuộc vào các đồng xu của Alice và $b_\ell$ chỉ phụ thuộc vào các đồng xu của Bob.
2. Cây có $L \le 2^c$ lá. Làm tròn mỗi $a_\ell(x)$ tới bội gần nhất của $\frac{1}{6L}$. Nếu $x \ne x'$ cho cùng một vectơ làm tròn, chứng minh rằng lần chạy trên $(x, x')$ cho đầu ra $1$ với xác suất ít nhất $\frac{1}{2}$.
3. Kết luận rằng $2^n \le (6L + 1)^L$, rồi $n \le 2^c (c + 3)$, và hoàn tất chứng minh.
:::

::: exercise exr:fing-lovasz-rank {level=4}
Cho $G$ là một đồ thị hai phía có $n$ đỉnh ở mỗi phía và cỡ lớn nhất của một cặp ghép là $\nu(G)$. Chứng minh rằng hạng của $E(G)$ trên trường các hàm hữu tỷ theo các $x_{ij}$ là $\nu(G)$, và biến điều này thành một thuật toán ngẫu nhiên hóa tìm một cặp ghép lớn nhất. Hãy dùng các bước sau.

1. Nếu một định thức con $k \times k$ của $E(G)$ không phải là đa thức không thì $G$ có một cặp ghép cỡ $k$.
2. Một cặp ghép cỡ $\nu(G)$ cho một định thức con $\nu(G) \times \nu(G)$ không phải là đa thức không.
3. Với các giá trị ngẫu nhiên từ $\mathbb{F}_p$, hạng của ma trận không bao giờ lớn hơn $\nu(G)$, và nó bằng $\nu(G)$ với xác suất ít nhất $1 - \nu(G)/p$.
4. Tìm các hàng và các cột của một ma trận con khả nghịch cỡ $\nu(G) \times \nu(G)$. Dùng chúng và phép kiểm tra của @sec:fing-matching-test để tìm một cặp ghép lớn nhất với số định thức là đa thức.

So sánh với @thm:gmx-lovasz-rank, phát biểu cùng sự kiện này cho ma trận Tutte của một đồ thị bất kỳ.
:::

::: exercise exr:fing-lean {level=2 lean=true}
Chứng minh trong Lean phép đếm đứng sau @thm:fing-freivalds: trên `ZMod 2`, một vectơ khác không $d$ có độ dài $n$ có tích vô hướng $0$ với đúng $2^{n-1}$ vectơ $r$.

```lean
import Mathlib

open Finset

theorem card_dot_zero (n : ℕ) (d : Fin n → ZMod 2) (hd : d ≠ 0) :
    (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card = 2 ^ (n - 1) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một phép kiểm tra có thể sai thì không phải là chứng minh. Khi nào một phép kiểm tra có sai số dưới $2^{-60}$ đáng tin hơn một phép tính dài không có bit ngẫu nhiên? Hãy nghĩ tới tỷ lệ lỗi của phần cứng.
- Phép kiểm tra Freivalds, phép kiểm tra bằng dấu vân tay và phép kiểm tra cặp ghép đều tính giá trị của một đa thức tại một điểm ngẫu nhiên. Với mỗi phép, hãy nêu đa thức, bậc của nó, các biến của nó và tập các điểm.
- *Dạy lại cho người khác.* Hãy giải thích bổ đề cô lập trên bảng trong mười phút. Bắt đầu với ngưỡng của một phần tử, và nói vì sao cận không phụ thuộc vào số tập của họ.
- Dự án: chạy @alg:fing-mvv trên các đồ thị hai phía ngẫu nhiên với $N = m$, $2m$ và $4m$, có ghi hạt giống. Ghi lại tỷ lệ các lần chạy tìm được một cặp ghép, và so sánh nó với $1 - m/N$.
