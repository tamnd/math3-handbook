---
title: "Làm tròn bằng một đồng xu"
source: content/C7-combinatorial-optimization/10-lp-rounding/04-lpro-random.md
source_hash: "bc26c3f0"
translator: agent
reviewed_by: ""
---

Lấy hai công tắc $x$ và $y$ và bốn nguyện vọng: “$x$ hoặc $y$”, “$x$ hoặc không $y$”, “không $x$ hoặc $y$”, “không $x$ hoặc không $y$”. Mỗi vị trí của các công tắc làm hỏng đúng một nguyện vọng. Nếu cả hai đều bật, thì nguyện vọng cuối cùng hỏng. Vậy nhiều nhất ba trong bốn nguyện vọng được thỏa mãn, và vị trí nào cũng thỏa mãn ba. Với hàng trăm công tắc và hàng nghìn nguyện vọng, làm sao ta tìm được một vị trí tốt?

::: definition def:lpro-max-sat (Bài toán thỏa được cực đại) {lean="none: Mathlib không có bài toán tối ưu cho các công thức"}
Cho các biến Boole $x_1, \dots, x_n$ và các mệnh đề tuyển $C_1, \dots, C_m$ với các trọng số $w_1, \dots, w_m \ge 0$. Một mệnh đề tuyển là một tập khác rỗng các literal $x_i$ hoặc $\neg x_i$, nối với nhau bằng “hoặc”, trong đó không biến nào xuất hiện hai lần. **Bài toán thỏa được cực đại** yêu cầu tìm các giá trị chân lý sao cho các mệnh đề tuyển được thỏa mãn có tổng trọng số lớn nhất.
:::

Điều kiện về các mệnh đề tuyển chỉ để cho gọn. Một mệnh đề tuyển có cả $x_i$ và $\neg x_i$ thì luôn đúng, nên ta tính trọng số của nó rồi xóa nó. Một mệnh đề tuyển rỗng không bao giờ đúng, và ta cũng xóa nó. Nếu mọi mệnh đề tuyển có thể cùng đúng, thì công thức là thỏa được, và việc quyết định điều này là NP-đầy đủ.

## Một đồng xu cân đối

Tung một đồng xu cân đối cho mỗi biến. Một mệnh đề tuyển có $k$ literal chỉ sai khi cả $k$ lần tung đều bất lợi cho nó. Điều này có xác suất $2^{-k}$. Vậy mệnh đề tuyển này đúng với xác suất $1 - 2^{-k}$, và số này ít nhất là $\frac12$. Giá trị kỳ vọng của một tổng là tổng của các giá trị kỳ vọng (@thm:linearity-expectation-finite). Vậy trọng số kỳ vọng của các mệnh đề tuyển đúng là
$$ \sum_{j=1}^{m} w_j \bigl( 1 - 2^{-k_j} \bigr) \ge \frac12 \sum_{j=1}^{m} w_j , $$ {#eq:lpro-fair}
trong đó $k_j$ là số literal của $C_j$. Đồng xu này hoàn toàn không xem các mệnh đề tuyển, và nó đạt tỉ số $\frac12$ theo giá trị kỳ vọng. Các mệnh đề tuyển dài thì dễ đối với nó. Một mệnh đề tuyển có một literal duy nhất là trường hợp xấu.

## Bài toán quy hoạch làm đồng xu

Gọi $P_j$ là tập các $i$ mà $x_i$ nằm trong $C_j$, và $N_j$ là tập các $i$ mà $\neg x_i$ nằm trong $C_j$. Bài toán quy hoạch có một số $y_i$ cho mỗi biến và một số $z_j$ cho mỗi mệnh đề tuyển:
$$ \max \sum_{j} w_j z_j \quad \text{với điều kiện} \quad \sum_{i \in P_j} y_i + \sum_{i \in N_j} (1 - y_i) \ge z_j , \quad 0 \le y_i \le 1, \quad 0 \le z_j \le 1 . $$ {#eq:lpro-sat-program}
Các giá trị chân lý cho một điểm chấp nhận được: đặt $y_i = 1$ cho đúng, $y_i = 0$ cho sai, và $z_j = 1$ cho một mệnh đề tuyển đúng. Vậy giá trị $L$ của bài toán quy hoạch là một cận *trên* của giá trị tối ưu. Với bốn nguyện vọng, bài toán quy hoạch chọn $y = (\frac12, \frac12)$ và $z = (1, 1, 1, 1)$. Giá trị của nó là 4, và giá trị tối ưu là 3.

Ở đây, làm tròn với ngưỡng $\frac12$ là một ý tưởng tồi, vì không có gì nghiêng về một trong hai phía. Thay vào đó, ta đọc $y_i$ như một xác suất. Cho $x_i$ đúng với xác suất $y_i$, và các biến độc lập với nhau. Cách này được gọi là **phép làm tròn ngẫu nhiên hóa**.

Đồng xu này tốt đến mức nào với một mệnh đề tuyển có $k$ literal? Gọi $q_1, \dots, q_k$ là các xác suất để các literal của nó đúng, tức là $y_i$ hoặc $1 - y_i$. Bài toán quy hoạch có $q_1 + \dots + q_k \ge z_j$. Nếu $z_j = 1$ và $k = 1$, thì mệnh đề tuyển này chắc chắn đúng. Nếu $k = 2$, trường hợp xấu nhất là $q = (\frac12, \frac12)$ với xác suất $\frac34$. Với $k$ lớn, trường hợp xấu nhất có $q_l = \frac1k$, và xác suất gần $1 - \frac1e \approx 0.632$. Các mệnh đề tuyển ngắn thì dễ đối với đồng xu này. Vậy hai đồng xu có thế mạnh trái ngược nhau, như @fig:lpro-coins cho thấy.

::: figure fig:lpro-coins {fig=c7-lpro-coins width=0.9}
Các cận dưới của xác suất để một mệnh đề tuyển có $k$ literal đúng, với $z_j = 1$. Đường nét đứt có các hình vuông là đồng xu cân đối, $1 - 2^{-k}$. Đường chấm có các tam giác là đồng xu của bài toán quy hoạch, $1 - (1 - \frac1k)^k$. Đường nét liền có các hình tròn là trung bình của hai đường kia. Nó không bao giờ nằm dưới đường mảnh ở $\frac34$, và nó nằm trên đường này khi $k = 1$ và $k = 2$.
:::

::: theorem thm:lpro-max-sat (Đồng xu tốt hơn trong hai đồng xu) {lean="none: Mathlib không có bài toán tối ưu cho các công thức; được các phép thử Go kiểm tra"}
Cho $C_1, \dots, C_m$ là các mệnh đề tuyển như trong @def:lpro-max-sat, với các trọng số $w_j \ge 0$. Gọi $(y, z)$ là một nghiệm tối ưu của @eq:lpro-sat-program, và $L$ là giá trị của nó.

1. Với các đồng xu cân đối, trọng số kỳ vọng của các mệnh đề tuyển đúng ít nhất là $\frac12 \sum_j w_j \ge \frac12 L$.
2. Với các xác suất $y_i$, một mệnh đề tuyển có $k$ literal đúng với xác suất ít nhất là $\bigl( 1 - (1 - \frac1k)^k \bigr) z_j$. Trọng số kỳ vọng của các mệnh đề tuyển đúng ít nhất là $(1 - \frac1e) L$.
3. Một trong hai giá trị kỳ vọng này ít nhất là $\frac34 L$. Nếu ta chạy cả hai và giữ kết quả tốt hơn, thì trọng số kỳ vọng ít nhất là $\frac34 L$.
:::

::: proof
*Phần 1* là @eq:lpro-fair, cùng với $z_j \le 1$.

*Phần 2.* Các đồng xu độc lập và mệnh đề tuyển này có $k$ biến khác nhau. Vậy nó sai với xác suất $\prod_{l} (1 - q_l)$. Trung bình nhân của các số không âm nhiều nhất bằng trung bình cộng, và $\sum_l q_l \ge z_j$. Do đó
$$ \prod_{l=1}^{k} (1 - q_l) \le \Bigl( \frac1k \sum_{l=1}^{k} (1 - q_l) \Bigr)^k \le \Bigl( 1 - \frac{z_j}{k} \Bigr)^k . $$
Hàm $g(z) = 1 - (1 - \frac zk)^k$ lõm trên $[0, 1]$, vì đạo hàm $(1 - \frac zk)^{k-1}$ của nó không tăng. Đồ thị của một hàm lõm nằm phía trên dây cung giữa hai điểm của đồ thị. Với $g(0) = 0$, điều này nói rằng $g(z) \ge z \, g(1)$, và đó là khẳng định thứ nhất. Với khẳng định thứ hai, $1 - t \le e^{-t}$ cho $(1 - \frac1k)^k \le e^{-1}$. Bây giờ hãy cộng trên mọi mệnh đề tuyển.

*Phần 3.* Đặt $a_k = 1 - 2^{-k}$ và $b_k = 1 - (1 - \frac1k)^k$. Trung bình của hai giá trị kỳ vọng ít nhất là $\sum_j w_j \frac{a_k + b_k}{2} z_j$ với $k = k_j$, trong đó ta đã dùng $a_k \ge a_k z_j$. Với $k = 1$, ta có $a_1 + b_1 = \frac12 + 1 = \frac32$, và với $k = 2$, ta có $a_2 + b_2 = \frac34 + \frac34 = \frac32$. Với $k \ge 3$, ta có $a_k + b_k \ge \frac78 + 1 - \frac1e > 1.5$. Vậy trung bình ít nhất là $\frac34 L$, và giá trị lớn hơn trong hai giá trị ít nhất bằng trung bình. Trong mọi trường hợp, kết quả tốt hơn ít nhất bằng trung bình của hai kết quả, nên trọng số kỳ vọng của nó cũng ít nhất là $\frac34 L$.
:::

Bốn nguyện vọng cho thấy $\frac34$ là giới hạn của một chứng minh so sánh với $L$: ở đó $\operatorname{opt} = 3 = \frac34 L$.

## Không cần đồng xu

Một giá trị kỳ vọng không phải là một lời hứa cho một lần chạy. Nhưng có một phương pháp không cần may mắn. Nó chỉ dùng điều này: *có một* kết quả nào đó ít nhất tốt bằng giá trị kỳ vọng, và ta tính được các giá trị kỳ vọng.

Gọi $\mathbb{E}(p)$ là trọng số kỳ vọng nếu $x_i$ đúng với xác suất $p_i$, một cách độc lập. Ta có một công thức cho nó, với $q_l = p_i$ hoặc $q_l = 1 - p_i$ cho các literal của mệnh đề tuyển $C_j$:
$$ \mathbb{E}(p) = \sum_{j=1}^{m} w_j \Bigl( 1 - \prod_{l \in C_j} (1 - q_l) \Bigr) . $$ {#eq:lpro-expected}
Bây giờ hãy quyết định $x_1$. Tính $\mathbb{E}$ với $p_1 = 1$ và với $p_1 = 0$, lấy giá trị lớn hơn, và tiếp tục với $x_2$.

```go file=examples/C7/approx/sat.go region=decide
q := append([]*big.Rat(nil), p...)
for v := range q {
    q[v] = rat(1)
    yes := Expected(clauses, q)
    q[v] = rat(0)
    no := Expected(clauses, q)
    if yes.Cmp(no) >= 0 {
        q[v] = rat(1)
    }
    values = append(values, q[v].Sign() > 0)
}
```

::: proposition prop:lpro-derandomize (Bỏ đồng xu) {lean="none: phát biểu nói về một thuật toán; được các phép thử Go kiểm tra"}
Cho $p_1, \dots, p_n \in [0, 1]$. Phương pháp trên kết thúc với các giá trị chân lý mà các mệnh đề tuyển đúng của chúng có trọng số ít nhất là $\mathbb{E}(p)$. Nếu ta chỉ tính lại các mệnh đề tuyển chứa biến đang xét, thì phương pháp cần $O(n + \sum_j k_j)$ phép toán trên các số. Với $p_i$ và $w_j$ hữu tỉ, phép tính chính xác chạy trong thời gian đa thức.
:::

::: proof
Công thức @eq:lpro-expected là tuyến tính theo từng $p_i$ riêng lẻ, vì không biến nào xuất hiện hai lần trong một mệnh đề tuyển. Vậy khi cố định các xác suất khác,
$$ \mathbb{E}(p) = p_i \mathbb{E}(p \text{ với } p_i = 1) + (1 - p_i) \mathbb{E}(p \text{ với } p_i = 0) . $$
Hai số này là các giá trị kỳ vọng có điều kiện khi “$x_i$ đúng” và khi “$x_i$ sai”. Trung bình có trọng số của chúng là $\mathbb{E}(p)$, nên số lớn hơn ít nhất là $\mathbb{E}(p)$. Giá trị này không bao giờ giảm. Sau $n$ bước, mọi $p_i$ bằng 0 hoặc 1, và $\mathbb{E}$ là trọng số của các mệnh đề tuyển đúng.

*Thời gian.* Với mỗi mệnh đề tuyển, hãy giữ tích của các thừa số của mọi literal đã được quyết định, và tích của các thừa số còn lại từ phải sang trái theo thứ tự của các biến. Các tích này cần $O(\sum_j k_j)$ phép toán. Khi $x_i$ được quyết định, mỗi mệnh đề tuyển có $x_i$ cần một số phép toán bị chặn bởi một hằng số. Tích của các số hữu tỉ có số chữ số nhiều nhất bằng tổng số chữ số của các thừa số, sai khác một hằng số nhân. Vậy độ dài của mọi số luôn là đa thức.
:::

Với đồng xu cân đối, cách này cho một thuật toán không dùng bài toán quy hoạch nào và không cần may mắn, và nó luôn đạt $\frac12 \sum_j w_j$. Nếu ta còn giải chính xác @eq:lpro-sat-program, dùng $y$ của nó làm các xác suất, và giữ kết quả tốt hơn trong hai kết quả, thì ta luôn đạt $\frac34 L$. Đoạn chương trình ngắn hơn và chậm hơn: nó tính lại mọi mệnh đề tuyển ở mỗi bước.

::: example ex:lpro-four-clauses (Bốn nguyện vọng)
Bắt đầu với $p = (\frac12, \frac12)$ và $\mathbb{E}(p) = 4 \cdot \frac34 = 3$. Nếu $x$ đúng, thì hai mệnh đề tuyển đầu đúng, và các mệnh đề tuyển kia đúng với xác suất $\frac12$. Điều này cho $1 + 1 + \frac12 + \frac12 = 3$, và “$x$ sai” cũng cho 3. Lấy $x$ đúng. Khi đó $y$ đúng cho $1 + 1 + 1 + 0 = 3$. Ta kết thúc với ba mệnh đề tuyển đúng.
:::

Bài toán phủ tập hợp cũng có một đồng xu: tung các đồng xu với các xác suất $x_i$ khoảng $\ln n$ lần, và bổ sung tập cho những phần tử vẫn chưa được phủ (@exr:lpro-set-coins). Với nhiều đường đi trong một mạng, đồng xu cho các tải nhỏ trên mọi cung cùng một lúc (@exr:lpro-routing).

::: check chk:lpro-random
1. Cho ba mệnh đề tuyển: $x$, $\neg x$ và “$x$ hoặc $y$”, với các trọng số 2, 1, 1. Tìm giá trị tối ưu, giá trị của đồng xu cân đối, và giá trị $L$ của bài toán quy hoạch.
2. Một công thức có bảy mệnh đề tuyển, mỗi mệnh đề có ba literal. Hãy dùng đồng xu cân đối để chứng minh rằng cả bảy có thể cùng đúng.
3. Mọi mệnh đề tuyển có ít nhất hai literal. Đồng xu cân đối có tỉ số nào?
:::
