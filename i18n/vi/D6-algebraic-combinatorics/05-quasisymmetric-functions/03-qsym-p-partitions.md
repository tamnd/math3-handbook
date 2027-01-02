---
title: "P-phân hoạch"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/03-qsym-p-partitions.md
source_hash: "baafe1ad"
translator: agent
reviewed_by: ""
---

Các cách điền của phần mở đầu là các ánh xạ từ ba ô vào tập các số nguyên, tăng dọc theo thứ tự của các ô. Trong mục này, ta thay các ô bằng một [[partial-order|tập sắp thứ tự]] hữu hạn bất kỳ. Khi đó một nhãn trên mỗi phần tử quyết định bất đẳng thức nào là ngặt. Tổng theo mọi ánh xạ như vậy là một hàm tựa đối xứng, và nó có một khai triển ngắn theo cơ sở $F_\alpha$.

## Tập sắp thứ tự được gán nhãn

Cho $P$ là một tập sắp thứ tự hữu hạn có $n$ phần tử. Ta viết $s <_P t$ cho thứ tự ngặt của $P$. Một *cách gán nhãn* của $P$ là một song ánh $\theta \colon P \to \{1, \dots, n\}$. Nó không cần tôn trọng thứ tự.

::: definition def:qsym-p-partition (P-phân hoạch) {lean="none: Mathlib không có P-phân hoạch"}
Cho $P$ là một tập sắp thứ tự hữu hạn với một cách gán nhãn $\theta$. Một **P-phân hoạch**, hay $(P, \theta)$-phân hoạch, là một ánh xạ $\sigma \colon P \to \{1, 2, 3, \dots\}$ sao cho với mọi $s <_P t$:

1. $\sigma(s) \le \sigma(t)$;
2. $\sigma(s) < \sigma(t)$ nếu thêm vào đó $\theta(s) > \theta(t)$.

Hàm sinh của các P-phân hoạch là

$$ K_{P, \theta} = \sum_\sigma \prod_{t \in P} x_{\sigma(t)} , $$ {#eq:qsym-p-partition}

với tổng lấy theo mọi $(P, \theta)$-phân hoạch $\sigma$.
:::

Vậy một P-phân hoạch không giảm dọc theo thứ tự. Nó tăng ngặt ở những chỗ nhãn giảm. Có hai loại cách gán nhãn ở hai thái cực. Một cách gán nhãn là *tự nhiên* nếu $s <_P t$ kéo theo $\theta(s) < \theta(t)$. Khi đó không có bất đẳng thức nào là ngặt, và các P-phân hoạch là mọi ánh xạ không giảm dọc theo thứ tự. Một cách gán nhãn là *ngặt* nếu $s <_P t$ kéo theo $\theta(s) > \theta(t)$. Khi đó mọi bất đẳng thức đều ngặt.

Lấy tập sắp thứ tự $V$ có ba phần tử với $a <_P b$ và $a <_P c$, như trong @fig:qsym-poset. Đây là thứ tự của ba ô trong phần mở đầu. Ở đây $a$ là ô góc, $b$ là ô thứ hai của hàng đầu, và $c$ là ô của hàng thứ hai. Cách gán nhãn $\theta(a), \theta(b), \theta(c) = 1, 2, 3$ là tự nhiên. Các P-phân hoạch của nó là các cách điền của phần mở đầu với các giá trị được tăng thêm $1$. Cách gán nhãn $3, 1, 2$ là ngặt, và các P-phân hoạch của nó có $\sigma(a) < \sigma(b)$ và $\sigma(a) < \sigma(c)$.

Nếu $P$ là một xích $t_1 <_P \dots <_P t_n$, thì $K_{P, \theta}$ là một hàm cơ bản. Thật vậy, đặt $w_j = \theta(t_j)$. Điều kiện đòi hỏi $\sigma(t_1) \le \dots \le \sigma(t_n)$, với một bước ngặt từ $t_j$ đến $t_{j+1}$ khi và chỉ khi $w_j > w_{j+1}$. Một cặp $t_a <_P t_b$ với $a + 1 < b$ không thêm điều kiện nào. Thật vậy, nếu $w_a > w_b$, thì một bước nào đó giữa chúng là một điểm giảm, nên đã có $\sigma(t_a) < \sigma(t_b)$. Vậy điều kiện chính là điều kiện của @eq:qsym-fundamental với $D = \operatorname{Des}(w)$, tập điểm giảm của hoán vị $w$ (@def:pst-descent). Vậy

$$ K_{P, \theta} = F_{n, \operatorname{Des}(w)} \quad \text{với một xích có các nhãn } w_1, \dots, w_n \text{ từ dưới lên.} $$

## Mở rộng tuyến tính

Một *mở rộng tuyến tính* của $P$ là một danh sách $t_1, \dots, t_n$ gồm mọi phần tử của $P$, trong đó $t_a <_P t_b$ kéo theo $a < b$. Nói cách khác, mỗi phần tử đứng sau mọi phần tử nằm dưới nó. Cách gán nhãn biến danh sách này thành từ $w = \theta(t_1) \theta(t_2) \cdots \theta(t_n)$, một hoán vị trong $S_n$. Gọi $\mathcal{L}(P, \theta)$ là tập các từ này. Tập này có một từ cho mỗi mở rộng tuyến tính, vì $\theta$ là một song ánh.

Tập sắp thứ tự $V$ có hai mở rộng tuyến tính, $a, b, c$ và $a, c, b$. Với cách gán nhãn tự nhiên, chúng cho các từ $123$ và $132$, với các tập điểm giảm $\varnothing$ và $\{2\}$. Với cách gán nhãn ngặt, chúng cho $312$ và $321$, với các tập điểm giảm $\{1\}$ và $\{1, 2\}$.

::: figure fig:qsym-poset {fig=d6-qsym-poset width=0.97}
Tập sắp thứ tự $V$ với $a$ nằm dưới $b$ và $c$. Mỗi phần tử mang nhãn của nó trong một hình tròn. Bên trái: cách gán nhãn tự nhiên $1, 2, 3$. Bên phải: cách gán nhãn ngặt $3, 1, 2$. Dưới mỗi bản là các từ của hai mở rộng tuyến tính của nó cùng với các tập điểm giảm của chúng.
:::

Mỗi mở rộng tuyến tính là một xích chứa thứ tự của $P$. Định lý tiếp theo nói rằng các P-phân hoạch của $P$ tách thành các P-phân hoạch của các xích này, không chồng lên nhau.

## Bổ đề cơ bản

Trước hết, ta xem song ánh trên một ví dụ. Lấy $V$ với cách gán nhãn ngặt $3, 1, 2$. Cho $\sigma(a) = 1$, $\sigma(b) = 2$ và $\sigma(c) = 2$. Sắp xếp các phần tử theo giá trị của chúng, và sắp xếp các giá trị bằng nhau theo nhãn. Vậy $a$ đứng đầu, rồi đến $b$ với nhãn $1$, rồi đến $c$ với nhãn $2$. Đây là mở rộng tuyến tính $a, b, c$, với từ $312$ và các giá trị $1, 2, 2$ theo thứ tự này. Các giá trị không giảm, và chúng tăng ngặt tại điểm giảm $1$ của $312$. Với $\sigma(b) = 3$ và $\sigma(c) = 2$, thứ tự là $a, c, b$. Nó cho từ $321$ và các giá trị $1, 2, 3$, tăng ngặt tại cả hai điểm giảm.

::: theorem thm:qsym-fundamental-lemma (Bổ đề cơ bản về P-phân hoạch) {lean="none: Mathlib không có P-phân hoạch"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n$ phần tử với một cách gán nhãn $\theta$. Xét các cặp $(w, i)$ gồm một từ $w \in \mathcal{L}(P, \theta)$ và một dãy số nguyên dương $i_1 \le \dots \le i_n$ sao cho $i_j < i_{j+1}$ với mọi $j \in \operatorname{Des}(w)$. Giả sử $w$ đến từ mở rộng tuyến tính $t_1, \dots, t_n$. Khi đó $\sigma(t_j) = i_j$ định nghĩa một song ánh từ tập các cặp này lên tập các $(P, \theta)$-phân hoạch. Do đó

$$ K_{P, \theta} = \sum_{w \in \mathcal{L}(P, \theta)} F_{n, \operatorname{Des}(w)} , $$ {#eq:qsym-fundamental-lemma}

và $K_{P, \theta}$ là một hàm tựa đối xứng thuần nhất bậc $n$.
:::

::: proof
Từ $\sigma$ đến một cặp. Sắp thứ tự $P$ như sau: $s$ đứng trước $t$ nếu $\sigma(s) < \sigma(t)$, hoặc nếu $\sigma(s) = \sigma(t)$ và $\theta(s) < \theta(t)$. Các nhãn khác nhau, nên đây là một thứ tự toàn phần. Gọi $t_1, \dots, t_n$ là danh sách các phần tử của $P$ theo thứ tự này, và đặt $w_j = \theta(t_j)$ và $i_j = \sigma(t_j)$.

1. Danh sách này là một mở rộng tuyến tính. Cho $s <_P t$. Khi đó $\sigma(s) \le \sigma(t)$. Nếu $\sigma(s) < \sigma(t)$, thì $s$ đứng trước. Nếu $\sigma(s) = \sigma(t)$, thì $\theta(s) < \theta(t)$, vì nếu không thì định nghĩa đòi hỏi một bước ngặt. Vậy trong trường hợp này $s$ cũng đứng trước.
2. Các giá trị $i_1 \le \dots \le i_n$ không giảm, theo cách sắp thứ tự. Cho $j \in \operatorname{Des}(w)$, tức là $\theta(t_j) > \theta(t_{j+1})$. Nếu $i_j = i_{j+1}$, thì cách sắp thứ tự xếp hai phần tử theo nhãn của chúng, và $\theta(t_j) < \theta(t_{j+1})$. Điều này sai, nên $i_j < i_{j+1}$.

Từ một cặp đến $\sigma$. Cho $(w, i)$ là một cặp như trong phát biểu, và đặt $\sigma(t_j) = i_j$. Cho $s = t_a$ và $t = t_b$ với $s <_P t$. Khi đó $a < b$, vì danh sách là một mở rộng tuyến tính, và do đó $\sigma(s) = i_a \le i_b = \sigma(t)$. Giờ giả sử thêm rằng $\theta(s) > \theta(t)$, tức là $w_a > w_b$. Từ này không thể tăng ở mọi bước từ chỗ $a$ đến chỗ $b$. Vậy một $j$ nào đó với $a \le j < b$ là một điểm giảm của $w$, và khi đó $i_a \le i_j < i_{j+1} \le i_b$. Vậy $\sigma$ là một $(P, \theta)$-phân hoạch.

Hai ánh xạ là ngược của nhau. Bắt đầu với một cặp $(w, i)$ và cho $a < b$. Nếu $i_a < i_b$, thì thứ tự đã sắp xếp đặt $t_a$ trước $t_b$. Nếu $i_a = i_b$, thì mọi giá trị từ chỗ $a$ đến chỗ $b$ bằng nhau. Vậy không có chỗ nào giữa chúng là một điểm giảm, từ tăng từ $w_a$ đến $w_b$, và quy tắc cho các giá trị bằng nhau cũng đặt $t_a$ trước. Do đó thứ tự đã sắp xếp của $\sigma$ lại là $t_1, \dots, t_n$, và nó cho lại $w$ và $i$. Theo chiều ngược lại, cặp được lập từ $\sigma$ cho lại các giá trị $\sigma(t_j) = i_j$ theo định nghĩa của nó.

Đơn thức của $\sigma$ là $\prod_t x_{\sigma(t)} = x_{i_1} \cdots x_{i_n}$. Vậy các P-phân hoạch với một $w$ cho trước góp đúng các số hạng của $F_{n, \operatorname{Des}(w)}$ trong @eq:qsym-fundamental. Điều này chứng minh @eq:qsym-fundamental-lemma. Mỗi $F_{n, D}$ thuộc $\operatorname{QSym}^n$, nên $K_{P, \theta}$ cũng vậy.
:::

Với tập sắp thứ tự $V$, bổ đề cho

$$ K_{V, (1, 2, 3)} = F_{3, \varnothing} + F_{3, \{2\}} , \qquad K_{V, (3, 1, 2)} = F_{3, \{1\}} + F_{3, \{1, 2\}} . $$

Trong tổng thứ nhất, từ $123$ gom các P-phân hoạch có $\sigma(b) \le \sigma(c)$. Từ $132$ gom các P-phân hoạch có $\sigma(c) < \sigma(b)$, với một bước ngặt duy nhất tại chỗ $2$. Đây là cách chia thành hai xích trong phần mở đầu.

Gói tính vế phải của @eq:qsym-fundamental-lemma từ danh sách các mở rộng tuyến tính.

```go file=examples/D6/quasi/quasi.go region=fundamental-lemma
for _, ext := range p.LinearExtensions() {
    w := make([]int, len(ext))
    for j, t := range ext {
        w[j] = theta[t]
    }
    r = r.Add(F(p.N, Des(w)), 1)
}
```

Một hàm khác của gói đếm trực tiếp các P-phân hoạch. Với mỗi hợp thành $\alpha$, hàm này đếm các $\sigma$ có đơn thức $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$, và số đếm này là hệ số của $M_\alpha$. Phép thử so sánh hai vế với mọi thứ tự bộ phận trong số $219$ thứ tự bộ phận trên bốn phần tử cho trước và với mọi cách gán nhãn trong số $24$ cách gán nhãn của mỗi thứ tự, tức là $5256$ trường hợp.

## Giá trị từ số 0

Phần mở đầu dùng các số trong ô $\ge 0$ và một biến $q$. Cho $\sigma$ là một ánh xạ từ $P$ vào $\{0, 1, 2, \dots\}$ thỏa mãn hai điều kiện của @def:qsym-p-partition. Khi đó $\sigma + 1$ là một $(P, \theta)$-phân hoạch, và mỗi $(P, \theta)$-phân hoạch nhận được theo cách này từ đúng một $\sigma$. Tổng các giá trị tăng thêm $n$. Đặt $x_i = q^i$ trong @eq:qsym-p-partition và chia cho $q^n$:

$$ \sum_{\sigma \colon P \to \{0, 1, \dots\}} q^{\sum_t \sigma(t)} = q^{-n} K_{P, \theta}(q, q^2, q^3, \dots) = K_{P, \theta}(1, q, q^2, \dots) . $$ {#eq:qsym-from-zero}

Bước cuối đúng vì $K_{P, \theta}$ thuần nhất bậc $n$. Vậy phép đếm với các giá trị từ $0$ là phép đặc biệt hóa chính $x_i = q^{i-1}$ của $K_{P, \theta}$, như trong @def:symf-principal. @sec:qsym-major-index tính phép đặc biệt hóa này cho mỗi $F_{n, D}$. Khi đó @eq:qsym-fundamental-lemma giải thích tử số $1 + q$ của @eq:qsym-opening-second: một số hạng cho mỗi từ của $V$.

::: check chk:qsym-p-partitions
1. Cho $P$ là xích $t_1 <_P t_2 <_P t_3$ với các nhãn $2, 3, 1$ từ dưới lên. Viết $K_{P, \theta}$ thành một hàm $F_{3, D}$ duy nhất.
2. Cho $P$ là một phản xích có hai phần tử (@def:mob-antichain), được gán nhãn $1$ và $2$. Tìm $\mathcal{L}(P, \theta)$ và khai triển $K_{P, \theta} = h_1^2$ theo cơ sở $F_\alpha$.
3. Với $V$ và cách gán nhãn ngặt, cặp $(w, i)$ nào ứng với $\sigma(a) = 2$, $\sigma(b) = 5$, $\sigma(c) = 3$?
:::
