---
title: Thuật toán của Moser và Tardos
source: content/D4-probabilistic-method/05-local-lemma/06-lll-moser-tardos.md
source_hash: "a2814df9"
translator: agent
reviewed_by: ""
---

Cận @eq:lll-product thường nhỏ theo hàm mũ theo số $n$ các biến cố. Nếu xác suất của một điểm tốt nhỏ đến vậy thì việc thử ngẫu nhiên cho đến khi thành công tốn trung bình một thời gian mũ. J. Beck đưa ra thuật toán nhanh đầu tiên năm 1991, dưới một điều kiện mạnh hơn điều kiện của bổ đề [@beck1991]. Năm 2010, R. A. Moser và G. Tardos tìm ra một thuật toán chạy được dưới chính điều kiện của @thm:lll-general [@mosertardos2010].

## Thuật toán lấy mẫu lại

Thuật toán làm việc trong khung cảnh của @lem:lll-variables: các biến cố phụ thuộc vào các biến độc lập.

::: definition def:lll-resampling (Khung cảnh của thuật toán lấy mẫu lại) {lean="none: the resampling algorithm is a random process, which is not modeled"}
Cho $X_1, \dots, X_m$ là các biến ngẫu nhiên độc lập, mỗi biến có hữu hạn giá trị. Với mỗi $i \in [n]$, cho $S_i \subseteq [m]$ khác rỗng, và cho $A_i$ là một biến cố được xác định bởi các $X_v$ với $v \in S_i$. Cho $\Gamma(i)$ là tập các $j \ne i$ có $S_j \cap S_i \ne \emptyset$. **Thuật toán Moser-Tardos**, hay thuật toán lấy mẫu lại, là @alg:lll-resample dưới đây. Mỗi lần đi qua bước 2 của nó là một lần lấy mẫu lại biến cố được chọn.
:::

::: algorithm alg:lll-resample (Thuật toán lấy mẫu lại)
1. rút mỗi $X_v$ theo phân phối của nó, một cách độc lập
2. chừng nào còn một $A_i$ xảy ra, chọn một $i$ như vậy theo một quy tắc cố định, và rút giá trị mới cho các $X_v$ với $v \in S_i$ theo phân phối của chúng, độc lập với mọi lần rút trước
3. trả về các giá trị của $X_1, \dots, X_m$
:::

Quy tắc chọn có thể nhìn vào quá khứ của lần chạy; chương trình lấy biến cố đứng đầu trong danh sách của nó. @alg:lll-hypergraph-coloring và @alg:lll-ksat là các trường hợp của cạnh và của mệnh đề tuyển. Trong chương trình, các biến phân phối đều trên $\{0, \dots, q - 1\}$, và `maxSteps` dừng một lần chạy quá dài.

```go file=examples/D4/locallemma/locallemma.go region=resample
x := make([]int, n)
for v := range x {
    x[v] = rng.IntN(q)
}
steps := 0
for {
    bad := -1
    for i, e := range events {
        if e.Holds(x) {
            bad = i // the first event that holds
            break
        }
    }
    if bad < 0 {
        return x, steps, true
    }
    if steps >= maxSteps {
        return x, steps, false
    }
    for _, v := range events[bad].Vars {
        x[v] = rng.IntN(q) // a new value, independent of the past
    }
    steps++
}
```

@fig:lll-resampling cho thấy một lần chạy của @alg:lll-ksat trên một công thức 3-SAT có bốn mệnh đề tuyển.

::: figure fig:lll-resampling {fig=d4-lll-resampling width=0.8}
Thuật toán lấy mẫu lại (@alg:lll-ksat, hạt giống 1) trên công thức $C_1 = x_1 \lor x_2 \lor \neg x_3$, $C_2 = \neg x_2 \lor x_3 \lor x_4$, $C_3 = x_3 \lor \neg x_4 \lor x_5$, $C_4 = \neg x_1 \lor \neg x_3 \lor \neg x_5$. Hàng $t$ là phép gán sau $t$ lần lấy mẫu lại, với mệnh đề tuyển bị vi phạm đầu tiên ở bên phải. Các ô vuông đánh dấu những giá trị được rút lại. Sau 4 lần lấy mẫu lại $C_1$, $C_4$, $C_2$ và $C_1$, phép gán $0, 1, 1, 1, 1$ thỏa mãn mọi mệnh đề tuyển.
:::

Trong @fig:lll-resampling, cả bốn mệnh đề tuyển đều chứa $x_3$, nên $d = 3$ và $e \cdot 2^{-3} \cdot 4 \approx 1.36 > 1$. Định lý dưới đây không áp dụng được, vậy mà lần chạy vẫn kết thúc. Định lý chặn độ dài trung bình của mọi lần chạy mà điều kiện được thỏa mãn.

::: theorem thm:lll-moser-tardos (Moser và Tardos) {lean="none: rests on def:lll-resampling"}
Trong khung cảnh của @def:lll-resampling, cho $x_1, \dots, x_n$ trong $[0, 1)$ thỏa mãn @eq:lll-general. Khi đó với mỗi $i$, số trung bình các lần lấy mẫu lại $A_i$ không vượt quá $x_i/(1 - x_i)$. Vậy số trung bình của tất cả các lần lấy mẫu lại không vượt quá
$$ \sum_{i=1}^{n} \frac{x_i}{1 - x_i} , $$ {#eq:lll-moser-tardos}
thuật toán dừng với xác suất 1, và kết quả của nó tránh được mọi biến cố $A_i$.
:::

Trong trường hợp đối xứng của @cor:lll-symmetric với $d \ge 1$, các trọng số $x_i = 1/(d + 1)$ cho cận $n/d$. Với vòng các khối của @ex:lll-ring-weights, cận là $8 \cdot (1/3)/(2/3) = 4$. Chứng minh ghi lại lý do của mỗi lần lấy mẫu lại.

## Cây chứng kiến

Chạy thuật toán, và cho $C(t)$ là biến cố được lấy mẫu lại ở bước $t = 1, 2, \dots$. Dãy $C(1), C(2), \dots$ là nhật ký của lần chạy. Ta gọi $A_i$ và $A_j$ là gần nhau khi $j \in \Gamma(i) \cup \{i\}$.

::: definition def:lll-witness-tree (Cây chứng kiến) {lean="none: rests on runs of the resampling algorithm"}
Cho $t$ là một bước của một lần chạy. Cây chứng kiến $\tau(t)$ là một [[rooted-tree|cây có gốc]] mà các đỉnh mang nhãn là các biến cố. Ban đầu nó chỉ có một gốc mang nhãn $C(t)$. Sau đó lần lượt xét $s = t - 1, t - 2, \dots, 1$. Nếu có một đỉnh của cây có nhãn gần $C(s)$ thì thêm một con mang nhãn $C(s)$ vào một đỉnh như vậy có độ sâu lớn nhất, đỉnh đầu tiên theo một thứ tự cố định. Nếu không thì bỏ qua bước $s$.
:::

::: example ex:lll-witness (Một cây chứng kiến)
Trong @fig:lll-witness-tree, các biến cố $A_1, \dots, A_4$ phụ thuộc vào các biến $\{x_i, x_{i+1}\}$, nên $A_i$ và $A_j$ gần nhau khi $|i - j| \le 1$. Nhật ký là $A_1, A_3, A_2, A_4, A_1, A_2, A_1, A_3$. Cây $\tau(8)$ có gốc $A_3$. Bước 7 lấy mẫu lại $A_1$, không gần $A_3$, nên bị bỏ qua. Bước 6 thêm $A_2$ bên dưới gốc, và bước 5 thêm $A_1$ bên dưới $A_2$ này. Bước 4 thêm $A_4$ bên dưới gốc, đỉnh duy nhất gần $A_4$. Bước 3 thêm $A_2$ ở độ sâu 3, bên dưới $A_1$, đỉnh sâu nhất gần nó. Các bước 2 và 1 thêm $A_3$ và $A_1$ bên dưới $A_2$ này, ở độ sâu 4.
:::

::: figure fig:lll-witness-tree {fig=d4-lll-witness-tree width=1}
(a) Một nhật ký gồm 8 lần lấy mẫu lại các biến cố $A_1, \dots, A_4$, trong đó $A_i$ phụ thuộc vào $x_i$ và $x_{i+1}$. Bước 7 (màu xám) bị bỏ qua trong $\tau(8)$. (b) Cây chứng kiến $\tau(8)$, với bước của mỗi đỉnh ghi ở bên trái nó. Cây có độ sâu 4, và hai đỉnh cùng độ sâu có nhãn không có biến chung.
:::

Hai sự kiện sau suy ra từ @def:lll-witness-tree.

1. Hai bước khác nhau $s < t$ có hai cây chứng kiến khác nhau. Nếu $C(s) \ne C(t)$ thì hai gốc khác nhau. Nếu $C(s) = C(t) = A_i$ thì mọi lần lấy mẫu lại $A_i$ cho tới bước $t$ đều gần gốc của $\tau(t)$, nên đều có một đỉnh. Vậy $\tau(t)$ có nhiều đỉnh mang nhãn $A_i$ hơn $\tau(s)$.
2. Hai đỉnh cùng độ sâu có nhãn không gần nhau. Khi đỉnh thêm sau trong hai đỉnh được thêm vào, đỉnh kia đã ở trong cây, và một nhãn gần sẽ đặt đỉnh mới sâu hơn.

Theo sự kiện 2, các con của một đỉnh có nhãn khác nhau, nên một cây chứng kiến được xác định bởi các nhãn của nó, sai khác thứ tự các con. Ta gọi một cây có gốc được gán nhãn là một *cây hợp lệ* khi các con của mỗi đỉnh có nhãn khác nhau, và các nhãn này đều gần nhãn của đỉnh đó. Mọi cây chứng kiến đều là một cây hợp lệ. Ta nói một cây hợp lệ $\tau$ xuất hiện trong nhật ký khi $\tau = \tau(t)$ với một $t$ nào đó.

::: lemma lem:lll-witness-tree (Xác suất của một cây chứng kiến) {lean="none: rests on def:lll-witness-tree"}
Với mọi cây hợp lệ $\tau$,
$$ \mathbb{P}(\tau \text{ xuất hiện trong nhật ký}) \le \prod_{u \in \tau} \mathbb{P}(A_{[u]}) , $$
trong đó $A_{[u]}$ là nhãn của đỉnh $u$.
:::

::: proof
Rút trước toàn bộ phần ngẫu nhiên. Với mỗi biến $X_v$, lấy các bản sao độc lập $X_v^{(0)}, X_v^{(1)}, \dots$ có phân phối của $X_v$, tất cả đều độc lập. Cho thuật toán dùng $X_v^{(0)}$ lúc bắt đầu và dùng $X_v^{(r)}$ ở lần lấy mẫu lại thứ $r$ có liên quan tới $v$. Lần chạy có cùng phân phối như trước, vì mỗi giá trị mới độc lập với quá khứ.

Giả sử $\tau = \tau(t)$, và cho $u$ là một đỉnh của $\tau$ được thêm vào ứng với bước $s$, mang nhãn $A_i = C(s)$. Cho $v \in S_i$. Một bước $s' < s$ lấy mẫu lại một biến cố có biến $v$ thì có nhãn gần $A_i$. Khi $s'$ được xử lý, $u$ đã ở trong cây, nên $s'$ nhận một đỉnh sâu hơn $u$. Ngược lại, một đỉnh $w$ sâu hơn $u$ có nhãn chứa $v$ được thêm vào sau $u$, vì nếu không thì quy tắc độ sâu lớn nhất sẽ đặt $u$ bên dưới $w$. Vậy nó đến từ một bước trước $s$. Do đó ở bước $s$, biến $v$ có giá trị $X_v^{(r)}$, trong đó $r = r(u, v)$ là số đỉnh của $\tau$ sâu hơn $u$ có nhãn chứa $v$. Số này chỉ phụ thuộc vào $\tau$.

Cho $E_u$ là biến cố $A_i$ xảy ra khi mỗi $X_v$ với $v \in S_i$ lấy giá trị $X_v^{(r(u, v))}$. Khi đó $\tau = \tau(t)$ kéo theo mọi $E_u$ đều xảy ra, vì $A_i$ xảy ra ở bước $s$. Biến cố $E_u$ có xác suất $\mathbb{P}(A_i)$. Hai đỉnh có nhãn chung một biến $v$ nằm ở hai độ sâu khác nhau theo sự kiện 2, và đỉnh sâu hơn có giá trị $r(\cdot, v)$ nhỏ hơn. Vậy các đỉnh khác nhau dùng các bản sao khác nhau, các biến cố $E_u$ độc lập toàn phần, và
$$ \mathbb{P}(\tau \text{ xuất hiện}) \le \mathbb{P}\Big( \bigcap_{u \in \tau} E_u \Big) = \prod_{u \in \tau} \mathbb{P}(A_{[u]}) . \qquad \square $$
:::

## Chứng minh định lý

::: proof
Cho $N_i$ là số lần lấy mẫu lại $A_i$. Theo sự kiện 1, $N_i$ là số cây hợp lệ khác nhau có nhãn gốc $A_i$ xuất hiện trong nhật ký. Cho $T_i$ là tập các cây hợp lệ có nhãn gốc $A_i$. Viết $x'_j = x_j \prod_{l \in \Gamma(j)} (1 - x_l)$, nên $\mathbb{P}(A_j) \le x'_j$. Theo @lem:lll-witness-tree,
$$ \mathbb{E} N_i = \sum_{\tau \in T_i} \mathbb{P}(\tau \text{ xuất hiện}) \le \sum_{\tau \in T_i} \prod_{u \in \tau} x'_{[u]} . $$
Nếu $x_i = 0$ thì $x'_i = 0$ và $\mathbb{E} N_i = 0$. Cho $x_i > 0$.

Để chặn tổng này, ta cho một cây ngẫu nhiên lớn lên như một [[branching-process|quá trình phân nhánh]]. Bắt đầu với một gốc mang nhãn $A_i$. Mỗi đỉnh mang nhãn $A_j$ nhận, với mỗi $l \in \Gamma(j) \cup \{j\}$, một con mang nhãn $A_l$ với xác suất $x_l$, một cách độc lập. Cố định $\tau \in T_i$. Một đỉnh $u$ mang nhãn $A_j$ với tập nhãn các con $W_u$ có đúng các con này với xác suất
$$ \prod_{l \in W_u} x_l \prod_{l \in (\Gamma(j) \cup \{j\}) \setminus W_u} (1 - x_l) = \prod_{l \in W_u} \frac{x_l}{1 - x_l} \cdot (1 - x_j) \prod_{l \in \Gamma(j)} (1 - x_l) . $$
Nhân lại trên mọi đỉnh $u$ của $\tau$. Mỗi đỉnh khác gốc là con đúng một lần, nên xác suất để quá trình cho ra $\tau$ là
$$ p_\tau = \frac{1 - x_i}{x_i} \prod_{u \in \tau} x'_{[u]} . $$
Các biến cố “quá trình cho ra $\tau$” rời nhau với các $\tau$ khác nhau, nên $\sum_{\tau \in T_i} p_\tau \le 1$. Do đó
$$ \mathbb{E} N_i \le \frac{x_i}{1 - x_i} \sum_{\tau \in T_i} p_\tau \le \frac{x_i}{1 - x_i} . $$
Lấy tổng theo $i$, ta được @eq:lll-moser-tardos. Tổng số lần lấy mẫu lại có trung bình hữu hạn, nên nó hữu hạn với xác suất 1. Lần chạy chỉ dừng khi không $A_i$ nào xảy ra.
:::

Định lý cho một chứng minh thứ hai rằng có một điểm tránh được mọi biến cố, trong khung cảnh các biến. @thm:lll-general không cần các biến, và nó cho cận dưới @eq:lll-product của xác suất. @fig:lll-resample-count so sánh cận này với số trung bình các lần lấy mẫu lại trên các siêu đồ thị ngẫu nhiên.

::: figure fig:lll-resample-count {fig=d4-lll-resample-count width=1}
Số trung bình các lần lấy mẫu lại của @alg:lll-hypergraph-coloring qua 100 lần chạy (hạt giống 1 đến 100). Với mỗi $m = 100, 200, 400, 800, 1600$ có một siêu đồ thị 8-đều ngẫu nhiên với $m$ cạnh trên $2m$ đỉnh (hạt giống $m$), trong đó mỗi đỉnh nằm trong không quá 6 cạnh. Mỗi cạnh gặp $d \le 40$ cạnh khác, nên $e \cdot 2^{-7} (d + 1) \le 1$. Đường liền là cận $m/d$ của @thm:lll-moser-tardos, với $d = 34, 36, 38, 39, 40$. Đường gạch là $m \cdot 2^{-7}$, số trung bình các cạnh đơn sắc lúc bắt đầu. Các trung bình là 0.90, 1.55, 3.21, 6.48 và 13.35.
:::

Trong @fig:lll-resample-count, các trung bình gần với số cạnh xấu lúc bắt đầu: phần lớn các cạnh xấu được sửa bằng một lần lấy mẫu lại. Cận $m/d$ lớn hơn khoảng ba lần.

::: check chk:lll-moser-tardos
1. Một siêu đồ thị thỏa mãn @eq:lll-property-b với $d = 20$ và có 5000 cạnh. @thm:lll-moser-tardos nói gì về số trung bình các lần lấy mẫu lại?
2. Trong @ex:lll-witness, đổi $C(7)$ thành $A_4$. Bước 7 nằm ở đâu trong $\tau(8)$?
3. Vì sao hai đỉnh cùng độ sâu trong một cây chứng kiến có nhãn khác nhau?
:::
