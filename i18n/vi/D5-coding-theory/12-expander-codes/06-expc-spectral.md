---
title: "Độ giãn nở từ các trị riêng"
source: content/D5-coding-theory/12-expander-codes/06-expc-spectral.md
source_hash: "1b73135b"
translator: agent
reviewed_by: ""
---

Để kiểm tra trực tiếp @eq:expc-expansion, ta phải xét mọi tập nhỏ. Các trị riêng của một đồ thị thì dễ tính, và chúng cũng cho biết các cạnh của đồ thị được phân bố đều đến mức nào. Trong mục này, các vị trí của mã là các cạnh của một đồ thị, như trong công trình của R. M. Tanner [@tanner1981].

## Một bổ đề về số cạnh

Cho $G$ là một đồ thị $d$-chính quy trên $N \ge 2$ đỉnh, không có khuyên và cạnh bội. [[adjacency-matrix|Ma trận kề]] $A$ của nó đối xứng, nên nó có $N$ [[eigenvalue|trị riêng]] thực $\lambda_1 \ge \dots \ge \lambda_N$ (@thm:spectral-real). Mỗi hàng của $A$ có tổng bằng $d$, nên vectơ toàn số 1, ký hiệu $\mathbf{1}$, là một vectơ riêng ứng với $d$. Không trị riêng nào có độ lớn lớn hơn: nếu $Ax = \mu x$ và $|x_i|$ là phần tử có độ lớn lớn nhất thì $|\mu x_i| \le d|x_i|$. Vậy $\lambda_1 = d$. Đặt
$$ \lambda = \max(|\lambda_2|, |\lambda_N|) . $$ {#eq:expc-lambda}
Với các tập đỉnh $S$ và $T$, gọi $e(S, T)$ là số cặp $(s, t)$ với $s \in S$, $t \in T$ sao cho $st$ là một cạnh. Như vậy $e(S, S)$ bằng hai lần số cạnh nằm trong $S$.

::: lemma lem:expc-mixing (Các cạnh giữa hai tập) {lean="none: chứng minh cần một cơ sở trực chuẩn gồm các vectơ riêng của ma trận kề và trị tuyệt đối lớn thứ hai của các giá trị riêng; chứng minh dài"}
Cho $G$ là một đồ thị $d$-chính quy trên $N \ge 2$ đỉnh, và $\lambda$ như trong @eq:expc-lambda. Với mọi tập đỉnh $S$ và $T$,
$$ \Bigl| \, e(S, T) - \frac{d|S||T|}{N} \, \Bigr| \le \lambda \sqrt{|S||T|} . $$ {#eq:expc-mixing}
:::

::: proof
Chọn các vectơ riêng trực chuẩn $\mathbf{q}_1, \dots, \mathbf{q}_N$ ứng với $\lambda_1, \dots, \lambda_N$, với $\mathbf{q}_1 = \mathbf{1}/\sqrt{N}$. Gọi $\mathbf{x}$ và $\mathbf{y}$ là các vectơ 0-1 của $S$ và $T$, và đặt $a_k = \mathbf{q}_k \cdot \mathbf{x}$ và $b_k = \mathbf{q}_k \cdot \mathbf{y}$. Theo @eq:spectral-sum,
$$ e(S, T) = \mathbf{x}^{\mathsf T} A \mathbf{y} = \sum_{k=1}^{N} \lambda_k a_k b_k . $$
Ở đây $a_1 = |S|/\sqrt{N}$ và $b_1 = |T|/\sqrt{N}$, nên số hạng đầu tiên là $d|S||T|/N$. Theo bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz), các số hạng còn lại có tổng độ lớn nhiều nhất là
$$ \lambda \sum_{k \ge 2} |a_k b_k| \le \lambda \Bigl( \sum_k a_k^2 \Bigr)^{1/2} \Bigl( \sum_k b_k^2 \Bigr)^{1/2} = \lambda \sqrt{|S|} \sqrt{|T|} . $$
Bước cuối dùng $\sum_k a_k^2 = |\mathbf{x}|^2 = |S|$, và điều tương tự cho $T$.
:::

Trong một đồ thị ngẫu nhiên, khoảng $d|S||T|/N$ cặp sẽ được nối với nhau. Vì vậy bổ đề nói rằng một đồ thị có $\lambda$ nhỏ trông giống đồ thị ngẫu nhiên với mọi cặp tập (@fig:expc-mixing). Một đồ thị hai phía $d$-chính quy có trị riêng $-d$, với vectơ bằng $1$ ở một phía và $-1$ ở phía kia. Khi đó $\lambda = d$, và bổ đề không nói được điều gì hữu ích.

::: figure fig:expc-mixing {fig=d5-expc-mixing width=0.85}
Đồ thị trên $\mathbb{F}_{101}$ trong đó $x$ và $y$ được nối với nhau khi $x - y$ là một bình phương khác không. Đồ thị có $d = 50$ và $\lambda = (1 + \sqrt{101})/2 \approx 5.52$. Mỗi chấm ứng với một cặp ngẫu nhiên $(S, T)$. Với mỗi vòng tròn, $S$ là ngẫu nhiên, còn $T$ gồm các đỉnh có nhiều nhất hoặc ít nhất láng giềng trong $S$. Mọi điểm đều nằm giữa hai đường thẳng của @eq:expc-mixing.
:::

## Mã trên các cạnh

Cho $G$ là một đồ thị $d$-chính quy trên $N$ đỉnh, và đánh số $n = Nd/2$ cạnh của nó. Cho $C_0$ là một mã $[d, k_0, d_0]_q$, gọi là mã trong. Tại mỗi đỉnh, chọn một thứ tự cho $d$ cạnh của nó. Mã Tanner của $G$ và $C_0$ gồm mọi từ $x \in \mathbb{F}_q^n$ sao cho tại mỗi đỉnh, $d$ chữ cái trên các cạnh của nó tạo thành một từ của $C_0$. Với mã trong gồm mọi từ trọng số chẵn, mỗi đỉnh là một phép kiểm tra chẵn lẻ.

::: algorithm alg:expc-tanner (Ma trận kiểm tra của một mã trên các cạnh)
1. đầu vào: danh sách $n$ cạnh của $G$ và một ma trận kiểm tra $H_0$ của $C_0$
2. với mỗi đỉnh $v$ và với mỗi hàng $(h_1, \dots, h_d)$ của $H_0$:
3. | viết một hàng độ dài $n$ có phần tử $h_k$ ở chỗ của cạnh thứ $k$ tại $v$, và 0 ở những chỗ khác
4. đầu ra: ma trận gồm $N(d - k_0)$ hàng
:::

::: lean alg:expc-tanner
:::

```go file=examples/D5/expander/expander.go region=tanner
var at []int // the edges at v
for e, uv := range edges {
    if uv[0] == v || uv[1] == v {
        at = append(at, e)
    }
}
for _, check := range inner {
    row := make([]int, len(edges))
    for k, e := range at {
        row[e] = check[k]
    }
    h = append(h, row)
}
```

::: theorem thm:expc-tanner-distance (Tốc độ và khoảng cách của một mã trên các cạnh) {lean="none: dựa trên lem:expc-mixing"}
Cho $G$ là một đồ thị $d$-chính quy trên $N \ge 2$ đỉnh với $d \ge 1$ và $\lambda$ như trong @eq:expc-lambda. Cho mã trong có tốc độ $r_0 = k_0/d$ và khoảng cách tương đối $\delta_0 = d_0/d$, và đặt $n = Nd/2$. Khi đó mã Tanner có tốc độ ít nhất là $2r_0 - 1$, và mỗi từ mã khác không có trọng số ít nhất là
$$ n \, \delta_0 \Bigl( \delta_0 - \frac{\lambda}{d} \Bigr) . $$ {#eq:expc-tanner-distance}
:::

::: proof
Ma trận kiểm tra có $N(d - k_0) = Nd(1 - r_0) = 2n(1 - r_0)$ hàng. Theo @prop:expc-ldpc-rate, tốc độ ít nhất là $1 - 2(1 - r_0) = 2r_0 - 1$.

Gọi $F$ là tập các cạnh mang chữ cái khác không trong một từ mã khác không, và $S$ là tập các đầu mút của những cạnh này. Tại một đỉnh của $S$, các chữ cái tạo thành một từ khác không của $C_0$, nên có ít nhất $d_0$ cạnh của $F$ gặp nhau ở đó. Mỗi cạnh của $F$ có cả hai đầu mút trong $S$. Theo @lem:expc-mixing,
$$ d_0 |S| \le 2|F| \le e(S, S) \le \frac{d|S|^2}{N} + \lambda|S| . $$
Chia cho $d|S|$, ta được $|S| \ge N(\delta_0 - \lambda/d)$. Vậy $|F| \ge d_0|S|/2 \ge \frac{Nd}{2} \, \delta_0 (\delta_0 - \lambda/d)$.
:::

Cận này chỉ nói được điều gì đó khi $\delta_0 > \lambda/d$. Nó đúng với mọi thứ tự của các cạnh tại các đỉnh.

::: example ex:expc-k8 (Mã Hamming trên các cạnh của $K_8$)
Mỗi đỉnh của [[complete-graph|đồ thị đầy đủ]] $K_8$ có 7 cạnh, nên mã trong có thể là mã $[7, 4, 3]$ (@fig:expc-zemor). Ở đây $n = 28$. Ma trận kề là $J - I$ với $J$ là ma trận toàn số 1, nên các trị riêng của nó là $7$ và $-1$, và $\lambda = 1$. Tốc độ ít nhất là $1/7$, nên số chiều ít nhất là 4. Trọng số của một từ mã khác không ít nhất là $28 \cdot \frac{3}{7} \cdot \frac{2}{7} \approx 3.4$, nên khoảng cách tối thiểu ít nhất là 4. Ta sắp các cạnh tại $v$ theo đầu mút còn lại của chúng và lấy ma trận của @ex:expc-seven. Chương trình tìm được số chiều 6 và khoảng cách tối thiểu 6.
:::

::: figure fig:expc-zemor {fig=d5-expc-zemor width=0.62}
Một từ mã trọng số 6 trong @ex:expc-k8. Các cạnh đậm mang chữ cái 1. Tại mỗi đỉnh trong bốn đỉnh của $S$ có ba cạnh đậm gặp nhau, và chúng tạo thành một từ trọng số 3 của mã trong.
:::

## Các họ tốt và một bộ giải mã

Một đồ thị $d$-chính quy được gọi là một đồ thị Ramanujan nếu mọi trị riêng khác $d$ và $-d$ đều có độ lớn nhiều nhất là $2\sqrt{d - 1}$. A. Lubotzky, R. Phillips và P. Sarnak đã dựng các họ vô hạn những đồ thị như vậy với $d = p + 1$, cho mọi số nguyên tố $p$ mà $p - 1$ chia hết cho 4 [@lubotzky1988]. Trong số đó có những họ không có trị riêng $-d$, và ở đó $\lambda/d < 2/\sqrt{d}$. Lấy một $\delta_0$ cố định với $0 < \delta_0 < 1/2$ và $h_2(\delta_0) < 1/2$, cùng các mã trong nhị phân có tốc độ lớn hơn $1/2$ và khoảng cách tương đối ít nhất là $\delta_0$. Chúng tồn tại với mọi $d$ đủ lớn theo @prop:cbd-random-good. Nếu $d$ đủ lớn thì $\delta_0 > 2/\sqrt{d}$, và các mã Tanner của một họ đồ thị là tốt tiệm cận. D22 (Lý thuyết đồ thị phổ và đồ thị giãn nở) sẽ nghiên cứu những đồ thị như vậy.

G. Zémor đã cải tiến bộ giải mã cho các mã này. Ông lấy một đồ thị hai phía, để các cạnh tại các đỉnh bên trái rời nhau, và các cạnh tại các đỉnh bên phải cũng vậy. Một vòng giải mã mã trong tại mọi đỉnh bên trái, vòng tiếp theo tại mọi đỉnh bên phải, và cứ thế.

::: proposition prop:expc-zemor (Bộ giải mã của Zémor, chỉ phát biểu) {lean="none: Mathlib không có bộ giải mã của Zemor; sách không chứng minh kết quả này"}
Cho $G$ là một đồ thị hai phía $d$-chính quy với $N$ đỉnh ở mỗi phía, và $\lambda$ là trị riêng lớn thứ hai của nó. Cho mã trong là mã nhị phân có khoảng cách tối thiểu $d_0 = \delta_0 d > 3\lambda$, và cho $0 < \beta < 1$ cố định. Khi đó bộ giải mã với các vòng luân phiên sửa được mọi mẫu gồm nhiều nhất
$$ \beta \, \frac{\delta_0}{2} \Bigl( \frac{\delta_0}{2} - \frac{\lambda}{d} \Bigr) n $$
lỗi, trong đó $n = Nd$, sau $O(\log n)$ vòng. Với $d$ cố định, mọi vòng cộng lại có thể thực hiện bằng $O(n)$ phép toán.
:::

Định lý này là của [@zemor2001]. Ta lấy phát biểu của nó từ [@barg2005, Lemma 2]. @exr:expc-bipartite-edges chứng minh cận cho khoảng cách của các mã này.

::: check chk:expc-spectral
1. Đồ thị $K_8$ có $d = 7$ và $\lambda = 1$. @lem:expc-mixing nói gì về $e(S, T)$ với hai tập rời nhau gồm 4 đỉnh? Giá trị đúng là bao nhiêu?
2. Mã trong nào làm cho $C(G)$ là một mã mà các từ là các tập cạnh có bậc chẵn tại mỗi đỉnh? Với $d = 10$ và $\lambda = 4$, @thm:expc-tanner-distance nói gì về khoảng cách của mã đó?
3. Mã trong có tốc độ $1/2$. Cận về tốc độ của @thm:expc-tanner-distance nói gì?
:::
