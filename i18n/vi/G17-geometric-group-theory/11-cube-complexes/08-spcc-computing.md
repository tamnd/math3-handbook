---
title: "Tính toán"
source: content/G17-geometric-group-theory/11-cube-complexes/08-spcc-computing.md
source_hash: "37aac54b"
translator: agent
reviewed_by: ""
---

Hai phép biến đổi của Mục 11.4 cho một thuật toán nhanh, và phép bổ sung của Mục 11.6 chỉ cần các bảng mũi tên.

::: algorithm alg:spcc-normal-form (Dạng chuẩn tắc)
Đầu vào: một đồ thị $\Gamma$, một thứ tự của các chữ cái và một từ $w$. Đầu ra: dạng chuẩn tắc của $w$ trong $A_\Gamma$.

1. Bắt đầu với từ rỗng $r$. Với mỗi chữ cái $x$ của $w$, từ trái sang phải, đi ngược từ cuối của $r$ qua mọi chữ cái được nối với $x$. Nếu chữ cái tiếp theo là $x^{-1}$, xóa nó khỏi $r$. Nếu không, thêm $x$ vào cuối $r$.
2. Xét các chữ cái của $r$ được nối với mọi chữ cái đứng trước chúng. Chuyển chữ cái đầu tiên trong số này, theo thứ tự của các chữ cái, sang đầu ra. Lặp lại với phần còn lại của $r$ cho đến khi $r$ rỗng.
:::

*Bước 1 là đúng.* Từ $r$ luôn là rút gọn. Nếu $rx$ không rút gọn thì theo @lem:spcc-cancel, $r = p\,x^{-1}u$ với $x$ được nối với mỗi chữ cái của $u$. Đây là điều mà phép tìm kiếm tìm thấy, và $rx = p\,u$ trong $A_\Gamma$. Vì $r \sim p\,u\,x^{-1}$, từ $p\,u$ là rút gọn. *Bước 2 là đúng.* Có thể chuyển một chữ cái lên đầu bằng các phép đổi chỗ khi và chỉ khi nó được nối với mọi chữ cái đứng trước nó. Vậy ta tìm được chữ cái đầu tiên nhỏ nhất trong mọi từ tương đương với $r$. Phần còn lại được xác định sai khác các phép đổi chỗ, như trong chứng minh của @thm:spcc-normal-form. Với một từ có $n$ chữ cái, bước 1 cần không quá $n^2$ phép so sánh. Bước 2, ở dạng đơn giản của chương trình, cần không quá một hằng số nhân với $n^3$.

Trong chương trình, các chữ cái là các số: $2v$ là đỉnh $v$, và $2v + 1$ là nghịch đảo của nó. Vậy `x^1` là nghịch đảo của `x`.

```go file=examples/G17/cubes/raag.go region=reduce
// Reduce cancels each letter against the last letter of the word before it that blocks it.
func (g Graph) Reduce(w []Letter) []Letter {
    var out []Letter
    for _, x := range w {
        i := len(out) - 1
        for i >= 0 && g.Joined(out[i], x) {
            i--
        }
        if i >= 0 && out[i] == x^1 {
            out = slices.Delete(out, i, i+1)
        } else {
            out = append(out, x)
        }
    }
    return out
}
```

Với đường đi $a, b, c, d$ và thứ tự $a, a^{-1}, b, b^{-1}, \dots$, chương trình cho các dạng chuẩn tắc sau. Một chữ hoa là một nghịch đảo.

| Từ | Dạng chuẩn tắc | Từ | Dạng chuẩn tắc |
|---|---|---|---|
| $cabACB$ | rỗng | $abcABC$ | $acAC$ |
| $adAD$ | $adAD$ | $dacDbA$ | $dacDAb$ |
| $bacBC$ | $a$ | $cbaBdC$ | $caCd$ |

::: algorithm alg:spcc-complete (Một phủ chứng tỏ rằng $g \notin H$)
Đầu vào: một đồ thị $\Gamma$, một phức compact $X$ với một phép đẳng cự địa phương đến $S_\Gamma$ dưới dạng một bảng các mũi tên $\sigma_x$, một đỉnh $x_0$ và một từ $w$. Đầu ra: các hoán vị $\tau_v$ xác định một phủ hữu hạn, và điểm cuối $y$ của từ.

1. Đi theo $w$ từ $x_0$. Nếu thiếu mũi tên với chữ cái $z$ tại $q$, tìm mọi đỉnh có thể đến được từ $q$ bằng các mũi tên có chữ cái được nối với $z$. Thêm một bản sao của mỗi đỉnh này, các mũi tên giữa các bản sao, và một mũi tên với chữ cái $z$ từ mỗi đỉnh đến bản sao của nó.
2. Gọi $y$ là điểm cuối của đường đi. Với mỗi $v \in V$, đi theo các mũi tên của $v$ từ mỗi đỉnh mà không có mũi tên nào của $v$ kết thúc tại đó. Từ đỉnh cuối, thêm một mũi tên đến đỉnh đầu.
3. Trả về các mũi tên và $y$. Nếu $y \neq x_0$ thì $w$ không thuộc $H$, và nhóm con ổn định của $x_0$ là một nhóm con có chỉ số hữu hạn chứa $H$ mà không chứa $w$.
:::

Bước 1 là @lem:spcc-attach, và bước 2 là @thm:spcc-completion. Trong đoạn mã tiếp theo, `Step[x][p]` là điểm cuối của mũi tên với chữ cái $x$ bắt đầu tại $p$, hoặc là $-1$.

```go file=examples/G17/cubes/complete.go region=close
// Close adds an arrow from the end of each longest path of arrows with one letter to its start.
func (p *Partial) Close() {
    for v := range p.G {
        x := Letter(2 * v)
        for start := range p.Step[x] {
            if p.Step[x^1][start] >= 0 {
                continue
            }
            end := start
            for p.Step[x][end] >= 0 {
                end = p.Step[x][end]
            }
            p.join(end, x, start)
        }
    }
}
```

Nếu $X$ là một đỉnh, thuật toán chứng tỏ rằng một từ rút gọn khác rỗng thì không bằng $1$. Bảng tiếp theo cho số lá.

| $\Gamma$ | Từ | Số lá | $\Gamma$ | Từ | Số lá |
|---|---|---|---|---|---|
| đường đi $a, b, c$ | $acb$ | $6$ | đường đi $a, b, c, d$ | $abcd$ | $8$ |
| đường đi $a, b, c, d$ | $adAD$ | $5$ | tam giác | $abc$ | $8$ |
| đường đi $a, b, c, d$ | $acbd$ | $8$ | chu trình $a, b, c, d, e$ | $acebd$ | $6$ |

Với tam giác, từ $abc$ cần cả khối lập phương. Để kiểm tra, chương trình lấy $750$ từ ngẫu nhiên có $8$ chữ cái và $250$ từ dài hơn bằng $1$ do cách dựng. Các đồ thị là một đường đi có bốn đỉnh và các chu trình có bốn và năm đỉnh. Với mỗi từ, nó rút gọn từ đó và bổ sung đường đi của kết quả. Trong mọi trường hợp, các mũi tên mới là các hoán vị, và các chữ cái được nối với nhau thì giao hoán. Từ ban đầu tác động lên điểm xuất phát giống như từ rút gọn của nó, và nó cố định điểm xuất phát khi và chỉ khi từ rút gọn là rỗng. Phủ lớn nhất có $25$ lá.

Một chương trình thứ hai trong cùng thư mục tìm các siêu phẳng của một phức gồm các hình vuông và kiểm tra bốn điều kiện của @def:spcc-special. Nó xác nhận các khẳng định về mặt trong @ex:spcc-genus-two, về chai Klein và về bốn hình ảnh của @fig:spcc-pathologies.

::: check chk:spcc-computing
1. Thực hiện bằng tay bước 1 của @alg:spcc-normal-form cho $c\,a\,b\,a^{-1}c^{-1}b^{-1}$ và đường đi $a, b, c, d$. Sau mỗi chữ cái, $r$ là gì?
2. Vì sao bước 2 của @alg:spcc-complete thêm một khuyên tại một đỉnh không có mũi tên nào của $v$?
:::
