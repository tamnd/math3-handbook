---
title: Quá trình phân nhánh
source: content/P1-probability/09-generating-functions-and-transforms/03-gf-branching.md
source_hash: "978bdeb6"
translator: agent
reviewed_by: ""
---

Hãy trở lại với các họ ở phần mở đầu. Một người đàn ông có $\xi$ con trai, trong đó $\mathbb{P}(\xi = 0) = \frac14$, $\mathbb{P}(\xi = 1) = \frac14$ và $\mathbb{P}(\xi = 2) = \frac12$. Mỗi người con trai lại có các con trai với cùng phân phối, độc lập với mọi người khác. Trung bình một người có $\frac14 + 2 \cdot \frac12 = 1.25$ con trai, nên kích thước trung bình của một thế hệ tăng như $1.25^n$. Thế nhưng gia đình trong @fig:gf-branching-tree cũng có thể dừng lại ngay: với xác suất $\frac14$ người đầu tiên không có con trai. Khả năng để họ này tuyệt tự vào một lúc nào đó là bao nhiêu? Cùng một mô hình mô tả các tế bào phân chia hoặc chết, các neutron trong một phản ứng dây chuyền, và một tin nhắn mà mỗi người đọc chuyển tiếp cho một số ngẫu nhiên người bạn.

## Mô hình

::: definition def:branching-process (Quá trình phân nhánh)
Cho $(p_k)_{k \ge 0}$ là một hàm khối xác suất trên $\{0, 1, 2, \ldots\}$, gọi là phân phối số con, với hàm sinh xác suất $G$. Cho $\xi_{n,i}$ với $n \ge 0$ và $i \ge 1$ là các biến ngẫu nhiên độc lập có phân phối này. Đặt $Z_0 = 1$ và
$$ Z_{n+1} = \xi_{n,1} + \xi_{n,2} + \cdots + \xi_{n, Z_n} , \qquad n \ge 0 , $$
với $Z_{n+1} = 0$ khi $Z_n = 0$. Dãy $Z_0, Z_1, Z_2, \ldots$ là một **quá trình phân nhánh**, còn gọi là quá trình Galton-Watson. **Xác suất tuyệt chủng** là
$$ q = \mathbb{P}(Z_n = 0 \text{ với ít nhất một } n) . $$
:::

::: lean def:branching-process
:::

Ở đây $Z_n$ là kích thước của thế hệ $n$, và $\xi_{n,i}$ là số con của thành viên thứ $i$ của thế hệ $n$. Ta viết $\mu = \sum_k k p_k$ cho số con trung bình, có thể bằng $+\infty$.

Kích thước $Z_{n+1}$ là một tổng ngẫu nhiên. Số số hạng $Z_n$ của nó chỉ phụ thuộc vào các biến $\xi_{m,i}$ với $m < n$, nên nó độc lập với các số hạng $\xi_{n,1}, \xi_{n,2}, \ldots$. Vậy @prop:gf-random-sum áp dụng được với $N = Z_n$ và cho $G_{Z_{n+1}}(s) = G_{Z_n}(G(s))$. Vì $G_{Z_0}(s) = s$, quy nạp cho mệnh đề tiếp theo.

::: proposition prop:gf-generation-pgf (Hàm sinh xác suất của một thế hệ)
Cho $G_n$ là phép lặp thứ $n$ của $G$: $G_0(s) = s$ và $G_{n+1}(s) = G_n(G(s))$. Khi đó $G_{Z_n} = G_n$ với mọi $n$, và cũng có $G_{n+1} = G(G_n)$. Nếu $\mu < \infty$ thì $\mathbb{E}[Z_n] = \mu^n$.
:::

::: proof
Khẳng định đầu tiên là phép quy nạp ở trên. Phép hợp thành các hàm có tính kết hợp, nên phép lặp $G \circ G \circ \cdots \circ G$ với $n + 1$ thừa số vừa là $G_n \circ G$ vừa là $G \circ G_n$. Với kỳ vọng, @prop:gf-random-sum và đẳng thức Wald (@thm:wald-identity) cho $\mathbb{E}[Z_{n+1}] = \mathbb{E}[Z_n] \, \mu$, và $\mathbb{E}[Z_0] = 1$.
:::

::: lean prop:gf-generation-pgf
:::

## Xác suất tuyệt chủng

Một khi $Z_n = 0$, mọi thế hệ sau đều rỗng. Vậy các biến cố $\{Z_n = 0\}$ tăng theo $n$, và hợp của chúng là biến cố tuyệt chủng. Theo tính liên tục của xác suất (@thm:continuity-of-probability),
$$ q = \lim_{n \to \infty} \mathbb{P}(Z_n = 0) = \lim_{n \to \infty} G_n(0) . $$
Viết $q_n = G_n(0)$, khả năng để gia đình đã tuyệt chủng trước hoặc tại thế hệ $n$. Khi đó $q_0 = 0$ và $q_{n+1} = G(G_n(0)) = G(q_n)$. Vậy các số $q_n$ đến từ phép lặp $G$, bắt đầu tại 0.

::: example ex:gf-extinction-example (Ví dụ: một gia đình có nhiều nhất hai con trai)
Với phân phối ở phần mở đầu, $G(s) = \frac14 + \frac14 s + \frac12 s^2$. Phép lặp cho
$$ q_1 = 0.25, \quad q_2 = 0.3438, \quad q_3 = 0.3950, \quad q_4 = 0.4268, \quad q_5 = 0.4478, \quad \ldots $$
Các số này tăng và có vẻ tiến về $\frac12$. Các điểm bất động của $G$ là nghiệm của $\frac14 + \frac14 s + \frac12 s^2 = s$, tức là $2s^2 - 3s + 1 = 0$, nên $s = \frac12$ hoặc $s = 1$. Định lý tiếp theo cho thấy $q$ là điểm nhỏ hơn: họ này tuyệt tự với xác suất $\frac12$.
:::

@fig:gf-extinction-fixed-point vẽ phép lặp. Mỗi bước đi lên đến đồ thị của $G$ rồi đi ngang sang đường chéo. Các bước dừng lại ở điểm đầu tiên mà đồ thị gặp đường chéo.

::: figure fig:gf-extinction-fixed-point {fig=p1-extinction-fixed-point width=1}
Xác suất tuyệt chủng như một điểm bất động. (a) Hàm sinh xác suất $G(s) = \frac14 + \frac14 s + \frac12 s^2$ và đường chéo. Hình bậc thang từ $s = 0$ cho $q_1 = G(0)$, $q_2 = G(q_1)$, và cứ thế, và nó leo lên đến điểm bất động nhỏ nhất $q = \frac12$. (b) Các số $q_n = \mathbb{P}(Z_n = 0)$ với ba phân phối số con Poisson. Với các kỳ vọng 0.8 và 1 chúng dần tới 1, chậm khi kỳ vọng bằng 1. Với kỳ vọng 1.5 chúng dần tới $q \approx 0.417$.
:::

::: theorem thm:extinction-probability (Xác suất tuyệt chủng)
Cho $Z_0, Z_1, \ldots$ là một quá trình phân nhánh với hàm sinh xác suất số con $G$ và kỳ vọng $\mu \in [0, \infty]$, và cho $p_1 < 1$.

1. Xác suất tuyệt chủng $q$ là nghiệm nhỏ nhất của $G(s) = s$ trong $[0, 1]$.
2. $q = 1$ nếu $\mu \le 1$, và $q < 1$ nếu $\mu > 1$.
:::

::: proof
Phần 1. Các số $q_n$ tăng đến $q$, và $G$ liên tục trên $[0, 1]$ (@prop:gf-pgf-properties). Vậy $q = \lim q_{n+1} = \lim G(q_n) = G(q)$, và $q$ là một điểm bất động. Cho $r \in [0, 1]$ là một điểm bất động bất kỳ. Khi đó $q_0 = 0 \le r$. Nếu $q_n \le r$ thì $q_{n+1} = G(q_n) \le G(r) = r$, vì $G$ tăng. Theo quy nạp $q_n \le r$ với mọi $n$, nên $q \le r$.

Phần 2. Đặt $h(s) = G(s) - s$ trên $[0, 1]$, để $h(1) = 0$ và $h(0) = p_0 \ge 0$. Các điểm bất động của $G$ là các không điểm của $h$.

Trước hết cho $p_0 + p_1 = 1$. Khi đó $G(s) = p_0 + p_1 s$ và $\mu = p_1 < 1$. Vì $p_0 = 1 - p_1 > 0$, phương trình $p_0 + p_1 s = s$ có nghiệm duy nhất $s = 1$. Vậy $q = 1$.

Bây giờ cho $p_k > 0$ với một $k \ge 2$ nào đó. Khi đó $G''(s) > 0$ với $0 < s < 1$, nên $G'$ tăng ngặt trên $[0, 1)$, và $G'(s)$ tăng đến $\mu$ khi $s \to 1$ (@prop:gf-pgf-moments). Hàm $h$ liên tục trên $[0, 1]$ và khả vi trên $(0, 1)$, với $h' = G' - 1$.

Cho $\mu \le 1$, và cho $0 \le s < 1$. Theo định lý giá trị trung bình (@thm:mean-value) có $c \in (s, 1)$ với $h(1) - h(s) = h'(c)(1 - s)$. Ở đây $G'(c) < \mu \le 1$, nên $h'(c) < 0$ và $h(s) > h(1) = 0$. Vậy $h$ không có không điểm trong $[0, 1)$, và $q = 1$.

Cho $\mu > 1$. Chọn $s_0 < 1$ với $G'(s_0) > 1$, và cho $s_0 < s < 1$. Định lý giá trị trung bình cho $c \in (s, 1)$ với $h(1) - h(s) = h'(c)(1 - s)$, và $h'(c) > G'(s_0) - 1 > 0$. Vậy $h(s) < 0$. Vì $h(0) \ge 0$, định lý giá trị trung gian (@thm:intermediate-value) cho một không điểm của $h$ trong $[0, s]$. Vậy $G$ có một điểm bất động nhỏ hơn 1, và $q < 1$ theo phần 1.
:::

::: lean thm:extinction-probability
:::

Trường hợp $p_1 = 1$ bị bỏ ra vì nó tầm thường: mỗi người có đúng một con trai, $Z_n = 1$ với mọi $n$, và $q = 0$ dù $\mu = 1$. Với phân phối ở phần mở đầu, $\mu = 1.25 > 1$, và định lý xác nhận $q = \frac12$.

## Mô phỏng

Ta có thể kiểm tra định lý bằng mô phỏng. Ta chạy quá trình nhiều lần và đếm các lần chạy bị tuyệt chủng. Một lần chạy không thể kéo dài mãi, nên ta dừng nó sau $n$ thế hệ, hoặc sớm hơn khi thế hệ đạt kích thước $M$. Một thế hệ lớn khó bị tuyệt chủng: mỗi nhánh trong $M$ nhánh của nó tuyệt chủng một cách độc lập, nên khả năng đó là $q^M$.

::: algorithm alg:branching (Tần suất tuyệt chủng của một quá trình phân nhánh)
1. cho phân phối số con $p_0, \ldots, p_m$, một số thế hệ $n$, một ngưỡng $M$ và một số lần chạy $N$
2. đặt $e = 0$
3. lặp lại $N$ lần
4. | đặt $z = 1$
5. | với $g = 1, \ldots, n$, khi $0 < z < M$
6. | | lấy $z$ giá trị từ phân phối số con, và đặt $z$ bằng tổng của chúng
7. | nếu $z = 0$ thì cộng 1 vào $e$
8. trả về $e / N$, tỉ lệ các lần chạy bị tuyệt chủng
:::

::: lean alg:branching
:::

Bản Go lấy mỗi giá trị bằng phép nghịch đảo: nó so sánh một số đều với các tổng riêng $p_0, p_0 + p_1, \ldots$ của phân phối.

```go file=examples/P1/branching/branching.go region=simulate
z := 1
for g := 1; g <= gens && z > 0 && z < maxSize; g++ {
    next := 0
    for i := 0; i < z; i++ {
        next += p.Draw(rng) // the children of member i
    }
    z = next
}
if z == 0 {
    extinct++
}
```

Gói này cũng tính $q$ như giới hạn của $q_{k+1} = G(q_k)$ từ $q_0 = 0$. Với phân phối ở phần mở đầu, với $n = 100$, $M = 1000$ và $N = 10000$ lần chạy, tỉ lệ các lần chạy bị tuyệt chủng là 0.5026, so với $q = \frac12$. @exr:gf-branching-compute yêu cầu bạn chạy nó cho các phân phối khác.

::: pitfall pit:gf-critical (Kỳ vọng bằng 1 không giữ cho quần thể ổn định)
Nếu mỗi thành viên có trung bình một con, thì $\mathbb{E}[Z_n] = 1$ với mọi $n$. Dễ bị cám dỗ kết luận rằng quần thể ở gần kích thước ban đầu. Nhưng theo @thm:extinction-probability nó tuyệt chủng với xác suất 1 khi $p_1 < 1$. Kỳ vọng vẫn bằng 1 vì số ít gia đình sống sót trở nên lớn.
:::

::: check chk:gf-branching
1. Mỗi tế bào phân chia thành hai tế bào với xác suất $\frac12$ và chết với xác suất $\frac12$. Hãy tìm $\mu$ và xác suất tuyệt chủng.
2. Phân phối số con là $\operatorname{Bin}(2, \frac34)$. Hãy tìm xác suất tuyệt chủng.
3. Một quá trình bắt đầu với ba thành viên thay vì một, và mỗi thành viên bắt đầu một gia đình độc lập của riêng mình với cùng phân phối số con. Vì sao xác suất tuyệt chủng là $q^3$?
:::
