---
title: "Tính toán với đồ thị ngẫu nhiên"
source: content/F8-model-theory/09-fraisse-limits/09-frai-computing.md
source_hash: "9e7052db"
translator: agent
reviewed_by: ""
---

Đồ thị chữ số là một bản sao của $\mathfrak{R}$ mà một chương trình dùng được: để biết hai số có kề nhau hay không, chỉ cần xem một chữ số nhị phân. Mục này tính các nhân chứng trong đồ thị ấy, rồi tìm các đồ thị hữu hạn thỏa mãn các tiên đề mở rộng đến một cỡ cho trước. Gói `randomgraph` có các chương trình này, và các kiểm thử của gói kiểm tra mỗi con số trong mục này.

## Các nhân chứng trong đồ thị chữ số

::: algorithm alg:frai-witness (Nhân chứng nhỏ nhất)
Đầu vào: hai tập hữu hạn rời nhau $U$ và $V$ gồm các số tự nhiên. Đầu ra: nhân chứng nhỏ nhất cho $U$ và $V$ trong đồ thị chữ số.

1. Lần lượt với $z = 0, 1, 2, \dots$: nếu $z \notin U \cup V$, $z$ được nối với mỗi $u \in U$, và $z$ không được nối với $v \in V$ nào, thì trả về $z$.

:::

Việc tìm kiếm này kết thúc, vì chứng minh của @prop:frai-digits cho nhân chứng $2^m + \sum_{u \in U} 2^u$. Vậy nhân chứng nhỏ nhất không vượt quá số này, và việc tìm kiếm không thử số nào lớn hơn nó.

```go file=examples/F8/randomgraph/frai_graph.go region=witness
for z := 0; z < limit; z++ {
    if IsWitness(adj, z, U, V) {
        return z
    }
}
return -1
```

Bảng sau so sánh nhân chứng nhỏ nhất với nhân chứng của công thức.

| $U$ | $V$ | nhân chứng nhỏ nhất | công thức |
|:---|:---|---:|---:|
| $\{0, 1\}$ | $\{2\}$ | $3$ | $11$ |
| $\{0, 1, 3\}$ | $\{2\}$ | $11$ | $27$ |
| $\{1, 2\}$ | $\{0, 3\}$ | $6$ | $22$ |
| $\{3, 5\}$ | $\{0, 1\}$ | $40$ | $104$ |

Trong hàng cuối cùng, một nhân chứng $z > 5$ có chữ số $1$ ở các vị trí $2^3$ và $2^5$, nên $z \geq 2^3 + 2^5 = 40$. Trong các số nhỏ hơn $5$, chỉ có $0$ và $2$ được nối với $5$, nhưng $0$ thuộc $V$, còn $2$ không được nối với $3$. Vậy nhân chứng nhỏ nhất có thể ở xa $U \cup V$, nhưng nó không bao giờ lớn hơn số mà công thức cho.

## Các đồ thị hữu hạn thỏa mãn các tiên đề mở rộng

Ta nói rằng một đồ thị hữu hạn có *tính chất mở rộng cho $m$* nếu nó thỏa mãn mỗi tiên đề mở rộng cho $k$ và $l$ với $k + l = m$. Đối với một đồ thị có ít nhất $m$ đỉnh, điều này cũng cho các tiên đề với $k + l < m$. Thật vậy, hãy thêm các đỉnh vào $V$ cho đến khi $U \cup V$ có $m$ phần tử; một nhân chứng cho cặp lớn hơn là một nhân chứng cho cặp nhỏ hơn.

Nếu $f(n, m) < 1$ trong @lem:frai-count, thì có một đồ thị trên $\{1, \dots, n\}$ có tính chất mở rộng cho $m$. Vậy có các đồ thị như thế với $5$, $28$, $111$ và $363$ đỉnh ứng với $m = 1, 2, 3, 4$. Chứng minh của bổ đề không cho ta biết phải lấy đồ thị nào. Một chương trình có thể lấy một đồ thị có các cạnh ngẫu nhiên rồi kiểm tra nó, nhưng cũng có một đồ thị mà ta có thể viết ra.

Cho $q$ là một lũy thừa của một số nguyên tố với $q \equiv 1 \pmod{4}$, và cho $\mathbb{F}_q$ là trường có $q$ phần tử. *Đồ thị Paley* $P_q$ có tập đỉnh $\mathbb{F}_q$, và hai đỉnh $a \neq b$ được nối với nhau nếu $a - b$ là một số chính phương khác $0$ trong $\mathbb{F}_q$. Quan hệ này đối xứng. Nhóm nhân của $\mathbb{F}_q$ là nhóm cyclic có cấp $q - 1$, và cấp này chia hết cho $4$, nên nhóm ấy có một phần tử $i$ có cấp $4$. Khi đó $i^2 = -1$, tức là $-1$ là một số chính phương, nên $b - a = -(a - b)$ là số chính phương khi $a - b$ là số chính phương. Các số chính phương chiếm một nửa số phần tử khác $0$, nên mỗi đỉnh có $(q - 1)/2$ điểm kề, và $P_q$ có $q (q - 1)/4$ cạnh. @fig:frai-paley cho thấy $P_{13}$.

::: figure fig:frai-paley {fig=f8-frai-paley width=0.6}
Đồ thị Paley $P_{13}$. Các đỉnh là các phần tử $0, 1, \dots, 12$ của $\mathbb{F}_{13}$, và hai đỉnh $a$ và $b$ được nối với nhau nếu $a - b$ là một trong các số chính phương $1, 3, 4, 9, 10, 12$. Đồ thị này có $39$ cạnh, và mỗi đỉnh có $6$ điểm kề.
:::

Để kiểm tra tính chất mở rộng cho $m$, chương trình duyệt qua mọi tập con $S$ có $m$ phần tử, mọi cách trong số $2^m$ cách chia $S$ thành $U$ và $V$, và mọi ứng viên $z$. Việc này cần khoảng $\binom{q}{m} 2^m q$ bước. Với $\mathbb{F}_9$, $\mathbb{F}_{25}$ và $\mathbb{F}_{49}$, chương trình dùng các số $a + b x$ với $a, b$ lấy theo môđun $p$ và $x^2 = r$, trong đó $r$ là số nhỏ nhất không phải là số chính phương theo môđun $p$.

Các kết quả cho $m = 1$ và $m = 2$ như sau. Đồ thị $P_5$, tức là chu trình có $5$ đỉnh, có tính chất mở rộng cho $1$ nhưng không có tính chất mở rộng cho $2$: hai đỉnh kề nhau không có điểm kề chung. Các đồ thị $P_9$, $P_{13}$, $P_{17}$ và $P_{25}$ có tính chất mở rộng cho $2$. Vậy $P_9$ là đồ thị Paley nhỏ nhất có tính chất ấy. Đó là đồ thị các nước đi của quân xe trong Mục 9.8. Thật vậy, với $x^2 = 2$, các số chính phương khác $0$ của $\mathbb{F}_9$ là $1, 2, x, 2x$, nên $a + b x$ và $c + d x$ được nối với nhau nếu $a = c$ hoặc $b = d$, nhưng không phải cả hai. Một bài tập yêu cầu tìm đồ thị Paley nhỏ nhất có tính chất mở rộng cho $3$.

Giả sử với mỗi $m$, mọi đồ thị Paley đủ lớn đều có tính chất mở rộng cho $m$. Khi đó chúng cho một chứng minh thứ hai rằng $\mathfrak{R}$ là giả hữu hạn. Ta không chứng minh giả thiết này ở đây; chương trình chỉ kiểm tra với $m$ nhỏ.

::: check chk:frai-computing

1. Hãy kiểm tra bằng tay rằng $40$ là một nhân chứng cho $U = \{3, 5\}$ và $V = \{0, 1\}$ trong đồ thị chữ số.
2. Vì sao $P_{13}$ không phải là một đồ thị có tính chất mở rộng cho $m = 13$?
3. Những số nào từ $1$ đến $12$ là số chính phương theo môđun $13$?

:::
