---
title: "Có bao nhiêu lát cắt nhỏ nhất"
source: content/D15-randomized-algorithms/01-min-cut-contraction/05-mcut-count.md
source_hash: "8d4b7be6"
translator: agent
reviewed_by: ""
---

@thm:mcut-karger cho mỗi lát cắt nhỏ nhất một cận dưới riêng. Một lần chạy trả về một lát cắt, nên tổng các cận của mọi lát cắt nhỏ nhất phải nhiều nhất là 1. Nhận xét đơn giản này đếm các lát cắt nhỏ nhất, và một thay đổi nhỏ của thuật toán đếm các lát cắt gần với nhỏ nhất. Trong mục này ta tính một lát cắt theo hai phía của nó: $(S, V \setminus S)$ và $(V \setminus S, S)$ là cùng một lát cắt, và lần chạy trả về lát cắt này khi hai nhóm cuối cùng của nó là $S$ và $V \setminus S$.

## Các lát cắt nhỏ nhất

::: corollary cor:mcut-count (Số lát cắt nhỏ nhất) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Một đa đồ thị liên thông có $n \ge 2$ đỉnh có nhiều nhất $\binom{n}{2}$ lát cắt nhỏ nhất.
:::

::: proof
Gọi $C_1, \dots, C_N$ là các lát cắt nhỏ nhất, và gọi $A_i$ là biến cố một lần chạy của @alg:mcut-contract trả về $C_i$. Một lần chạy trả về đúng một lát cắt, nên các biến cố $A_1, \dots, A_N$ rời nhau. Theo @thm:mcut-karger, mỗi biến cố có xác suất ít nhất là $1/\binom{n}{2}$. Do đó
$$ \frac{N}{\binom{n}{2}} \le \sum_{i=1}^{N} \mathbb{P}(A_i) = \mathbb{P}(A_1 \cup \dots \cup A_N) \le 1 , $$
và $N \le \binom{n}{2}$.
:::

Cận này đạt được. Cho $n \ge 3$, và đi một vòng quanh chu trình $C_n$. Một lát cắt $(S, V \setminus S)$ bị băng qua mỗi lần hành trình chuyển từ $S$ sang $V \setminus S$ hoặc ngược lại. Hành trình kết thúc ở nơi nó bắt đầu, và nó tới cả hai phía, nên nó băng qua một số chẵn lần, và ít nhất hai lần. Vậy mỗi lát cắt của $C_n$ có một số chẵn cạnh, ít nhất là 2. Hai cạnh bất kỳ chia chu trình thành hai đường đi, và hai đường đi này là hai phía của một lát cắt có đúng hai cạnh đó. Vậy $\lambda(C_n) = 2$, và các lát cắt nhỏ nhất là $\binom{n}{2}$ cặp cạnh.

::: example ex:mcut-cycle (Chu trình có sáu đỉnh)
Với $C_6$, mỗi lần chạy của @alg:mcut-contract trả về một lát cắt nhỏ nhất. Phép co một cạnh của một chu trình có $j \ge 4$ đỉnh cho một chu trình có $j - 1$ đỉnh, và phép co một cạnh của một tam giác để lại hai đỉnh được nối bằng hai cạnh song song, một lát cắt có kích thước 2. Vậy $\binom{6}{2} = 15$ biến cố $A_i$ của chứng minh trên có tổng xác suất bằng 1. Mỗi biến cố có xác suất ít nhất là $1/15$, nên mỗi biến cố có xác suất đúng bằng $1/15$. @fig:mcut-cycle cho thấy 15 lát cắt đó. Cùng lập luận này chỉ ra rằng mỗi lát cắt nhỏ nhất của $C_n$ xuất hiện với xác suất đúng bằng $1/\binom{n}{2}$, nên @thm:mcut-karger không thể cải thiện được với bất kỳ $n \ge 3$ nào.
:::

::: figure fig:mcut-cycle {fig=d15-mcut-cycle width=0.9}
15 lát cắt nhỏ nhất của chu trình $C_6$, trong năm cột và ba hàng. Trong mỗi hình lục giác, hai cạnh của lát cắt được vẽ có màu. Các đỉnh của một phía được vẽ bằng các vòng tròn rỗng, và các đỉnh của phía kia bằng các chấm đặc.
:::

Phần lớn các đồ thị có ít lát cắt nhỏ nhất hơn nhiều. Đồ thị $K_4$ có 4 trong số 6 lát cắt mà @cor:mcut-count cho phép, và $K_n$ có $n$ lát cắt nhỏ nhất với $n \ge 3$ (@exr:mcut-complete). Đồ thị của @fig:mcut-bridge chỉ có một, đó là cầu.

## Các lát cắt gần nhỏ nhất

Với một số $\alpha \ge 1$, một lát cắt $\alpha$-nhỏ nhất của $G$ là một lát cắt có nhiều nhất $\alpha \lambda(G)$ cạnh. Một **lát cắt gần nhỏ nhất** là một lát cắt $\alpha$-nhỏ nhất với một $\alpha$ cố định nào đó không phụ thuộc vào kích thước của đồ thị. Các lát cắt 1-nhỏ nhất là các lát cắt nhỏ nhất. Để đếm các lát cắt khác, hãy dừng các phép co cạnh sớm hơn, khi còn $r$ đỉnh, rồi lấy một lát cắt ngẫu nhiên của $r$ nhóm.

::: proposition prop:mcut-near-minimum (Số lát cắt gần nhỏ nhất) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $G$ là một đa đồ thị liên thông có $n \ge 2$ đỉnh, và cho $\alpha \ge 1$ là một số sao cho $r = 2\alpha$ là một số nguyên. Nếu $r \le n$, thì $G$ có nhiều nhất $(2^{r-1} - 1) \binom{n}{r}$ lát cắt $\alpha$-nhỏ nhất. Với mỗi $r \ge 2$, $G$ có ít hơn $n^{2\alpha}$ lát cắt $\alpha$-nhỏ nhất.
:::

::: proof
Cho $k = \lambda(G) \ge 1$. Trước hết cho $r \le n$. Chạy @alg:mcut-contract, nhưng dừng nó khi còn $r$ đỉnh. Sau đó chọn ngẫu nhiên đều một trong các lát cắt của đa đồ thị có $r$ đỉnh này, và trả về lát cắt của $G$ giữa các nhóm của hai phía của nó. Một đa đồ thị có $r$ đỉnh có $2^{r-1} - 1$ lát cắt: có $2^r - 2$ tập $S'$ thỏa mãn $\emptyset \ne S' \ne V$, và mỗi lát cắt ứng với hai tập trong số đó.

Cố định một lát cắt $C$ với $|C| \le \alpha k = rk/2$. Giả sử $j$ vòng đầu không chọn cạnh nào của $C$, và gọi $H$ là đa đồ thị sau các vòng đó, với $i = n - j$ đỉnh. Như trong chứng minh của @thm:mcut-karger, mọi cạnh của $C$ đều là cạnh của $H$, và $H$ có ít nhất $ik/2$ cạnh, vì $\lambda(H) \ge k$. Vậy vòng tiếp theo chọn một cạnh của $C$ với xác suất nhiều nhất là
$$ \frac{rk/2}{ik/2} = \frac{r}{i} . $$
Các vòng chạy với $i = n, n - 1, \dots, r + 1$, nên không cạnh nào của $C$ bị chọn với xác suất ít nhất là
$$ \prod_{i=r+1}^{n} \Bigl(1 - \frac{r}{i}\Bigr) = \prod_{i=r+1}^{n} \frac{i - r}{i} = \frac{(n - r)!}{n!/r!} = \binom{n}{r}^{-1} . $$
Trong trường hợp đó, mỗi nhóm trong $r$ nhóm nằm ở một phía của $C$, nên $C$ là lát cắt của $G$ ứng với một trong $2^{r-1} - 1$ lát cắt của đa đồ thị cuối cùng. Lựa chọn ngẫu nhiên lấy nó với xác suất $1/(2^{r-1} - 1)$. Vậy thủ tục trả về $C$ với xác suất ít nhất là $1/((2^{r-1} - 1)\binom{n}{r})$. Thủ tục trả về một lát cắt, nên các biến cố ứng với các lát cắt $C$ khác nhau rời nhau, và, như trong chứng minh của @cor:mcut-count, có nhiều nhất $(2^{r-1} - 1)\binom{n}{r}$ lát cắt như vậy.

Với bất đẳng thức ngặt, $\binom{n}{r} = n(n-1) \cdots (n-r+1)/r! < n^r/r!$, vì $r \ge 2$ và $n - 1 < n$. Ngoài ra $2^{r-1} \le r!$, bằng quy nạp theo $r$: điều này đúng với $r = 1$, và bước từ $r$ đến $r + 1$ nhân vế trái với 2 và vế phải với $r + 1 \ge 2$. Do đó
$$ (2^{r-1} - 1) \binom{n}{r} < 2^{r-1} \cdot \frac{n^r}{r!} \le n^r = n^{2\alpha} . $$
Cuối cùng cho $r > n$. Tổng số lát cắt của $G$ là $2^{n-1} - 1 < 2^{n-1} \le n^{n-1} < n^r$, vì $n \ge 2$.
:::

Với $\alpha = 1$, mệnh đề lại cho $\binom{n}{2}$. Với $\alpha = 3/2$, nó cho nhiều nhất $3 \binom{n}{3} < n^3$ lát cắt có nhiều nhất $3\lambda(G)/2$ cạnh. @exr:mcut-any-alpha bỏ điều kiện $2\alpha$ là một số nguyên, và @exr:mcut-sampling dùng phép đếm này để chỉ ra rằng một mẫu ngẫu nhiên của các cạnh giữ kích thước của mọi lát cắt theo đúng tỷ lệ.

::: example ex:mcut-near-complete (Các lát cắt gần nhỏ nhất của đồ thị đầy đủ)
Trong $K_n$, lát cắt với một phía gồm $s$ đỉnh có $s(n - s)$ cạnh, và $\lambda(K_n) = n - 1$. Với $1 \le s \le n/2$, kích thước $s(n - s)$ tăng theo $s$. Lấy $\alpha = 2$, nên $r = 4$, và cho $n \ge 8$. Một phía gồm 2 đỉnh cho $2(n - 2) \le 2(n - 1)$ cạnh, nên các lát cắt này là 2-nhỏ nhất. Một phía gồm 3 đỉnh cho $3(n - 3)$ cạnh, và $3(n - 3) > 2(n - 1)$ khi và chỉ khi $n > 7$.

Vậy các lát cắt 2-nhỏ nhất của $K_n$ là $n$ lát cắt với một phía gồm một đỉnh và $\binom{n}{2}$ lát cắt với một phía gồm hai đỉnh, tổng cộng $n(n + 1)/2$. Với $n = 10$, có 55 lát cắt như vậy. @prop:mcut-near-minimum cho phép $7 \binom{10}{4} = 1470$, và cận đơn giản hơn $n^{2\alpha}$ là $10^4$. Mệnh đề là một cận trên cho mọi đồ thị, và đồ thị dày $K_n$ nằm rất xa dưới cận đó.
:::

::: check chk:mcut-count

1. $C_5$ có bao nhiêu lát cắt nhỏ nhất? Một lần chạy trả về lát cắt với các phía $\{1, 2\}$ và $\{3, 4, 5\}$ với xác suất bao nhiêu, trong đó các đỉnh được đánh số dọc theo chu trình?
2. Với $n = 10$ và $\alpha = 2$, hãy tính cận $(2^{r-1} - 1) \binom{n}{r}$ và so sánh nó với $n^{2\alpha}$.
3. Một lần chạy của thủ tục trong chứng minh trả về một lát cắt. Vì sao phép đếm cần điều này?
:::
