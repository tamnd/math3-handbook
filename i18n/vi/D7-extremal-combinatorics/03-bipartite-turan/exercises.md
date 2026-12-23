---
title: "Bài tập"
source: content/D7-extremal-combinatorics/03-bipartite-turan/exercises.md
source_hash: "7b77fa23"
translator: agent
reviewed_by: ""
---

::: exercise exr:zara-four {level=1}
1. Viết ra một ma trận có 4 hàng, 4 cột, 9 số 1 và không có hình chữ nhật nào.
2. Chỉ ra rằng các cột của mỗi ma trận như vậy có 3, 2, 2, 2 số 1 theo một thứ tự nào đó.
3. Chỉ ra rằng mọi ma trận như vậy đều bằng nhau, sai khác thứ tự của các hàng và của các cột.
:::

::: exercise exr:zara-thirteen {level=1}
1. @thm:zara-kst-matrix cho cận trên nào cho $z(13, 13; 2, 2)$? So sánh nó với cận của @thm:zara-reiman.
2. @thm:zara-kst-matrix cho cận trên nào cho $z(13, 13; 3, 3)$?
:::

::: exercise exr:zara-squares-seven {level=1}
1. Liệt kê các bình phương khác 0 và các số không là thặng dư bậc hai modulo 7.
2. Trong trường $\mathbb{F}_7[\sqrt 3]$ có 49 phần tử, tính $(2 + \sqrt 3)(1 + 2 \sqrt 3)$ và phần tử nghịch đảo của $2 + \sqrt 3$. Kiểm tra tích bằng chuẩn.
3. Giả sử ta lấy $d = 2$ trong cách dựng ở @sec:zara-norm-graph với $p = 7$. Tìm hai phần tử khác 0 có tích bằng 0.
:::

::: exercise exr:zara-norm-nine {level=1}
Làm việc trong $\mathbb{F}_3[\sqrt 2]$.

1. Tính chuẩn và phần tử nghịch đảo của $1 + 2 \sqrt 2$.
2. Tính các lũy thừa của $1 + \sqrt 2$ đến lũy thừa thứ tám. Những phần tử nào xuất hiện?
:::

::: exercise exr:zara-six {level=2}
Chứng minh rằng $z(6, 6; 2, 2) = 16$. Với cận dưới, hãy bỏ một điểm và một đường thẳng của mặt phẳng Fano.
:::

::: exercise exr:zara-order-three {level=2}
1. Chứng minh rằng trong một mặt phẳng xạ ảnh cấp $q$, mỗi điểm nằm trên đúng $q + 1$ đường thẳng, và hai đường thẳng khác nhau gặp nhau tại đúng một điểm.
2. Lấy các điểm $0, 1, \dots, 12$, và với mỗi $i$ lấy tập $\{i, i + 1, i + 3, i + 9\}$, với các số modulo 13. Chứng minh rằng 13 tập này là các đường thẳng của một mặt phẳng xạ ảnh cấp 3. Ma trận liên thuộc của nó có bao nhiêu số 1?
3. Suy ra rằng $z(12, 12; 2, 2) \ge 45$.
:::

::: exercise exr:zara-k23 {level=2}
1. Cho $G$ là một đồ thị không chứa $K_{2,3}$, có $n \ge 1$ đỉnh. Đếm các cặp đỉnh kề của mỗi đỉnh, và chứng minh rằng $e(G) \le \frac{n}{4} \left( 1 + \sqrt{8n - 7} \right)$.
2. Đồ thị quân xe có các đỉnh là 16 ô của một bàn cờ 4 nhân 4. Hai ô kề nhau nếu chúng nằm trên cùng một hàng hoặc cùng một cột. Chỉ ra rằng đồ thị này và $K_4$ đạt được cận.
:::

::: exercise exr:zara-paths {level=2}
Cho $k \ge 1$. Chứng minh rằng một đồ thị có $n$ đỉnh và không có đường đi nào có $k$ cạnh thì có không quá $\frac{(k - 1) n}{2}$ cạnh. Chỉ ra rằng đẳng thức đúng với một đồ thị nào đó nếu $k$ là ước của $n$. Hãy dùng quy nạp theo $n$, và trong một đồ thị liên thông có các bậc lớn, hãy khép một đường đi dài nhất thành một chu trình.
:::

::: exercise exr:zara-trees {level=2}
Cho $T$ là một cây có $k \ge 2$ cạnh.

1. Chứng minh rằng mọi đồ thị trong đó mỗi đỉnh có bậc ít nhất là $k$ đều chứa $T$.
2. Suy ra rằng $\operatorname{ex}(n, T) < (k - 1) n$ với mọi $n \ge 1$.
3. Chỉ ra rằng trong phần 1, bậc ít nhất $k - 1$ là không đủ.
:::

::: exercise exr:zara-loops {level=2}
Cho $p$ là một số nguyên tố lẻ. Ta nói rằng một đỉnh $(A, a)$ của đồ thị chuẩn có khuyên nếu $N(A + A) = a^2$.

1. Chỉ ra rằng có đúng $p^2 - 1$ đỉnh có khuyên.
2. Suy ra rằng đồ thị chuẩn có $\frac{1}{2} (p^2 - 1)(p^3 - p^2 - 1)$ cạnh. Kiểm tra các số với $p = 3$ và $p = 7$ trong @ex:zara-norm-three.
:::

::: exercise exr:zara-eight-cycle {level=2}
Cho $k \ge 2$ và cho $p$ là một số nguyên tố.

1. Cho $z \ne w$ thuộc $\mathbb{F}_p$, và cho $s, t \in \mathbb{F}_p$ khác 0. Chỉ ra rằng $0$, $t \, \gamma(z)$, $t \, \gamma(z) + s \, \gamma(w)$ và $s \, \gamma(w)$ là các điểm của một chu trình $C_8$ trong $W_k(p)$.
2. Cho $k \ge 4$. Chỉ ra rằng mọi $C_8$ trong $W_k(p)$ đều có được từ một hình bình hành như vậy, với một góc ở một điểm $x$ bất kỳ thay cho 0. Suy ra rằng $W_k(p)$ có đúng $\frac{1}{8} p^{k+1} (p - 1)^3$ chu trình có độ dài 8.
:::

::: exercise exr:zara-rhombus {level=2}
1. Chỉ ra rằng một chu trình 4 đỉnh trong một đồ thị khoảng cách đơn vị luôn là một hình thoi: bốn điểm $a, b, c, d$ của nó, theo thứ tự này, thỏa mãn $a + c = b + d$.
2. Cho $v_1, \dots, v_k$ là các vectơ có độ dài 1 trong mặt phẳng sao cho $2^k$ tổng $\sum_{i \in S} v_i$ với $S \subseteq \{1, \dots, k\}$ đều khác nhau. Vì sao có những vectơ như vậy? Chỉ ra rằng $n = 2^k$ tổng này có ít nhất $\frac{1}{2} n \log_2 n$ cặp ở khoảng cách 1.
:::

::: exercise exr:zara-forest {level=3}
Cho $H$ là một rừng có $h$ đỉnh và ít nhất hai cạnh.

1. Chứng minh rằng $\lfloor n/2 \rfloor \le \operatorname{ex}(n, H) < (h - 2) n$ với mọi $n \ge 1$.
2. Cho $s \ge 2$, và cho $H$ gồm $s$ cạnh rời nhau. Chứng minh rằng $\operatorname{ex}(n, H)/n \to s - 1$ khi $n \to \infty$.
3. Cho $H$ là một hình sao có $s \ge 2$ cạnh. Tìm giới hạn của $\operatorname{ex}(n, H)/n$, và so sánh nó với phần 2.
:::

::: exercise exr:zara-unit-four-thirds {level=3}
1. Cho $P$ là một tập $n$ điểm trong mặt phẳng, có $U$ cặp ở khoảng cách 1. Vẽ đường tròn bán kính 1 quanh mỗi điểm của $P$. Làm theo @exr:altr-unit-circles, nhưng giữ lại mọi hằng số. Chỉ ra rằng có một đồ thị có $n$ đỉnh, ít nhất $U - n$ cạnh và số giao cắt không quá $n^2$.
2. Từ @thm:altr-crossing-lemma, suy ra rằng $U \le 5 n^{4/3}$.
3. Trong $\mathbb{R}^4$, lấy các điểm $\frac{1}{\sqrt 2} (\cos \alpha, \sin \alpha, 0, 0)$ và $\frac{1}{\sqrt 2} (0, 0, \cos \beta, \sin \beta)$. Chỉ ra rằng với mỗi $n \ge 1$, có $n$ điểm nào đó của $\mathbb{R}^4$ có ít nhất $\lfloor n^2/4 \rfloor$ cặp ở khoảng cách 1.
:::

::: exercise exr:zara-theta {level=3}
Chứng minh rằng $\operatorname{ex}(n, \theta_{3,3}) < 30 \, n^{4/3}$ với mọi $n \ge 1$. Hãy làm theo chứng minh của @thm:zara-bondy-simonovits với các tầng $V_0 = \{x\}$, $V_1$, $V_2$, $V_3$ trong một đồ thị hai phía $G'$ không chứa $\theta_{3,3}$ và có mọi bậc lớn hơn $\delta = 15 \, n^{1/3}$.

1. Chỉ ra rằng có ít hơn $3 (\lvert V_1 \rvert + \lvert V_2 \rvert)$ cạnh giữa $V_1$ và $V_2$. Hãy tìm một đồ thị theta với một đầu là $x$.
2. Chọn cho mỗi đỉnh của $V_2$ một đỉnh kề trong $V_1$ làm đỉnh cha. Chỉ ra rằng các đỉnh kề trong $V_2$ của một đỉnh thuộc $V_3$ có không quá hai đỉnh cha khác nhau.
3. Chỉ ra rằng có ít hơn $6 (\lvert V_2 \rvert + \lvert V_3 \rvert)$ cạnh giữa $V_2$ và $V_3$.
4. Hoàn thành chứng minh.
:::

::: exercise exr:zara-girth-deletion {level=3}
Cho $k \ge 2$.

1. Cho $0 < b < 1$ và $p = n^{b - 1}$. So sánh số cạnh trung bình của $G(n, p)$ với số trung bình các chu trình có độ dài $2k$ của nó khi $n \to \infty$. Với những $b$ nào thì số thứ hai nhỏ hơn số thứ nhất khi $n$ lớn? Giải thích vì sao phương pháp cho @eq:zara-deletion không thể cho một đồ thị có chu vi vòng lớn hơn $2k$ và có số cạnh bằng một hằng số nhân $n^{1 + 1/k}$.
2. Chứng minh rằng một đồ thị có $n \ge 1$ đỉnh và chu vi vòng lớn hơn $2k$ có ít hơn $n^{1 + 1/k} + n$ cạnh.
:::

::: exercise exr:zara-equality-graph {level=4 source=furedi1996a}
Cận Reiman cho một đồ thị $G$ có $n$ đỉnh và không chứa $C_4$ là $e(G) \le \frac{n}{4} (1 + \sqrt{4n - 3})$.

1. Giả sử đẳng thức xảy ra. Chỉ ra rằng hai đỉnh bất kỳ của $G$ có đúng một đỉnh kề chung, và mọi bậc bằng nhau.
2. Từ @thm:srg-friendship, suy ra rằng $n = 3$ và $G = K_3$.
3. Cho $q \ge 2$ là một số nguyên không phải là số chính phương, và cho $M$ là một ma trận liên thuộc đối xứng của một mặt phẳng xạ ảnh cấp $q$. Tính $M^2$, và dùng vết để chỉ ra rằng $M$ có đúng $q + 1$ số 1 trên đường chéo.
4. Ma trận $M$ cho đồ thị nào trên $q^2 + q + 1$ đỉnh không chứa $C_4$, và đồ thị đó có bao nhiêu cạnh?
:::

::: exercise exr:zara-triples {level=2 compute=true}
Viết một chương trình dựng đồ thị chuẩn với $p = 5$, và đếm các bộ ba đỉnh của nó theo số đỉnh kề chung. Kiểm tra kết quả bằng cách đếm các cặp gồm một đỉnh và ba đỉnh kề của đỉnh đó. Sau đó thay điều kiện $N(A + B) = ab$ bằng $N(A - B) = ab$. Những số nào thay đổi?
:::

::: exercise exr:zara-lean {level=2 lean=true}
1. Chứng minh trong Lean rằng một ma trận 3 nhân 3 với các phần tử là 0 và 1 và không có hình chữ nhật có không quá 6 số 1. Chỉ ra rằng có thể đạt được 6.
2. Trên giấy: chứng minh của phần 1 cộng điều kiện trên tất cả các hình chữ nhật. Cũng tổng đó cho gì với các ma trận có $n$ hàng và $n$ cột? Đó có phải là một cận tốt không?
:::

## Cùng trao đổi

1. Một người bạn nói: “Cận cho bảng 7 nhân 7 đếm các cặp, nên bảng tốt nhất phải là một hình học.” Phần nào của câu này đúng với $n = 7$? Điều gì không còn đúng với $n = 8$?
2. Đồ thị chuẩn và đồ thị $W_k(p)$ đều dùng một số nguyên tố $p$. Trong mỗi chứng minh trong hai chứng minh đó, ta dùng việc mọi số khác 0 modulo $p$ đều có phần tử nghịch đảo ở chỗ nào?
3. Chứng minh của cận cho các chu trình chẵn xét các tầng tính từ một đỉnh. Hãy giải thích bằng một hình vẽ vì sao các chu trình ngắn là chỗ khó, và một chu trình dài có dây cung khắc phục điều đó như thế nào.
4. Ngày nay, các tuyên bố về những giả thuyết cũ đôi khi xuất hiện dưới dạng bản thảo trước khi có người phản biện đọc chúng. Bạn sẽ dùng một tuyên bố như vậy trong công việc của mình như thế nào?
