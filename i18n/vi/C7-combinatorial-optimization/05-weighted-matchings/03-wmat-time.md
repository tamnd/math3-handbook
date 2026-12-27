---
title: "Thuật toán bông hoa và thời gian của nó"
source: content/C7-combinatorial-optimization/05-weighted-matchings/03-wmat-time.md
source_hash: "871d18b2"
translator: agent
reviewed_by: ""
---

Một đồ thị có hai phía không có chu trình lẻ. Trong các đồ thị khác, một phép tìm kiếm đường tăng có thể gặp một chu trình lẻ, và D3 cho thấy khi đó phải làm gì: co chu trình lẻ, được gọi là một [[blossom|bông hoa]], thành một đỉnh. Đó là @alg:gmat-blossom, và @thm:gmat-blossom-correct nói rằng nó tìm được một cặp ghép lớn nhất. Ta sẽ lại cần thuật toán này trong Mục 5.5, khi các cạnh có chi phí. Vì vậy bây giờ ta xem một chương trình thực hiện nó thế nào, và việc đó cần bao nhiêu bước.

Đây là những từ mà ta dùng. Một pha bắt đầu với một cây ở mỗi đỉnh tự do. Một đỉnh ở khoảng cách chẵn tới gốc của nó là đỉnh *ngoài*, và một đỉnh ở khoảng cách lẻ là đỉnh *trong*. D3 gọi chúng là chẵn và lẻ. Một đỉnh trong có một đỉnh cha, là đỉnh ngoài, và bạn cặp của nó trong cặp ghép cũng là đỉnh ngoài. Mọi đỉnh của một bông hoa đã co đều được coi là đỉnh ngoài. Với mỗi đỉnh ngoài, phép tìm kiếm xét từng cạnh ở đó.

## Không dựng đồ thị nhỏ

Nếu dựng một đồ thị mới cho mỗi phép co thì sẽ chậm. Chương trình giữ nguyên đồ thị và có các bảng với một ô cho mỗi đỉnh:

- `mate`, bạn cặp trong cặp ghép;
- `parent`, cho mỗi đỉnh trong;
- `base`, một cái tên của đỉnh đã co chứa $v$: hai đỉnh nằm trong cùng một đỉnh đã co nếu chúng có cùng đế;
- `bridge`, cho mỗi đỉnh trước là đỉnh trong rồi trở thành đỉnh ngoài trong một phép co.

Đế của một bông hoa là đỉnh mà tại đó cây đi vào bông hoa, nên bạn cặp của đế nằm bên ngoài, hoặc đế là gốc. Một đỉnh không nằm trong bông hoa nào là đế của chính nó. Cho cạnh $uv$ nối hai đỉnh ngoài của cùng một cây có đế khác nhau. Chương trình đi từ $u$ và từ $v$ về phía gốc, từ đế này tới đế kia, cho đến khi hai đường đi gặp nhau tại một đế $b$. Mọi đỉnh trên đường đi trước $b$ nhận đế $b$, và mọi đỉnh khác của các bông hoa mà đường đi qua ở đó cũng vậy. Đó là phép co.

Bảng `bridge` giải quyết một vấn đề khác. Giả sử một phép tìm kiếm về sau cần một đường tăng kết thúc tại một đỉnh $z$ nằm trong bông hoa. Làm sao ta tìm được đường ra khỏi bông hoa? Nếu $z$ là đỉnh ngoài trong cây, ta đi tới bạn cặp của nó rồi tới đỉnh cha, như trước. Nếu $z$ là đỉnh trong, ta phải đi vòng theo chiều kia của chu trình. Đường đi này qua cạnh $uv$ đã khép lại chu trình. Vì thế ta ghi cạnh này ở $z$, với đầu mút nằm về phía $z$ đứng trước.

::: example ex:wmat-bridge (Một đường đi qua một bông hoa)
Cho đồ thị có các đỉnh $r, a, b, c, d, e, f, g$ và các cạnh $ra$, $ab$, $bc$, $bd$, $cd$, $ce$, $ef$, $fg$. Cặp ghép là $ab$, $cd$, $ef$, còn $r$ và $g$ tự do. Phép tìm kiếm từ $r$ làm cho $a$ thành đỉnh trong và $b$ thành đỉnh ngoài, và phép tìm kiếm từ $g$ làm cho $f$ thành đỉnh trong và $e$ thành đỉnh ngoài. Rồi $b$ làm cho $c$ thành đỉnh trong và $d$ thành đỉnh ngoài. Bây giờ cạnh $bd$ nối hai đỉnh ngoài của một cây. Hai đường đi về gốc gặp nhau tại $b$. Vậy $b$, $c$, $d$ tạo thành một bông hoa có đế $b$, và chương trình ghi ở $c$ cây cầu từ $d$ tới $b$.

Cạnh $ec$ bây giờ nối hai đỉnh ngoài của hai cây. Từ $e$ ta đi $e, f, g$. Từ $c$ ta quay lại cây cầu, tức là $c, d$, rồi qua cây cầu tới $b$, và rồi $b, a, r$. Đường tăng là
$$ g, f, e, c, d, b, a, r . $$
Cặp ghép mới là $gf$, $ec$, $db$, $ar$. Nó hoàn hảo.
:::

Đây là phép co trong chương trình. Hàm `meet` tìm đế $b$.

```go file=examples/C7/matching/cardinality.go region=shrink
b := f.meet(u, v)
in := make([]bool, len(f.base)) // the bases on the cycle
for _, side := range [][2]int{{u, v}, {v, u}} {
    for x := f.base[side[0]]; x != b; x = f.base[f.parent[f.mate[x]]] {
        z := f.mate[x] // an inner vertex; it becomes outer
        f.bridge[z], f.outer[z] = side, true
        in[x], in[z] = true, true
        fresh = append(fresh, z)
    }
}
for x := range f.base {
    if in[f.base[x]] {
        f.base[x] = b
    }
}
```

Và hàm sau tìm đường đi xen kẽ từ một đỉnh ngoài `x` tới gốc của nó. Khi có đối số thứ hai, hàm dừng tại đỉnh `stop`.

```go file=examples/C7/matching/cardinality.go region=path
for {
    if q := f.bridge[x]; q[0] >= 0 { // x was inner: go back to the bridge and over it
        back := f.path(q[0], x)
        slices.Reverse(back)
        p, x = append(p, back...), q[1]
        continue
    }
    p = append(p, x)
    z := f.mate[x]
    if z < 0 {
        return p // x is the root
    }
    p = append(p, z)
    if z == stop {
        return p
    }
    x = f.parent[z]
}
```

## Đếm số bước

Hàm này có luôn cho một đường đi không? Phần trước cây cầu và phần sau nó không được gặp nhau. Đó là nửa đầu của chứng minh tiếp theo. Một bước là một lần xét một cạnh hoặc một lần truy cập một ô của một bảng.

::: proposition prop:wmat-cardinality-time (Thời gian tìm một cặp ghép lớn nhất) {lean="none: mệnh đề đếm số bước của một thuật toán"}
Cho $G$ là một đồ thị có $n$ đỉnh và $m$ cạnh, không có khuyên. Thuật toán bông hoa với bốn bảng tìm được một cặp ghép lớn nhất sau nhiều nhất $n/2 + 1$ pha. Mỗi pha cần $O(n^2 + m)$ bước. Vậy một đồ thị không có cạnh song song cần $O(n^3)$ bước.
:::

::: proof
Chương trình có các lựa chọn giống như @alg:gmat-blossom, và nó ghi chúng vào các bảng. Vậy theo @thm:gmat-blossom-correct, cặp ghép cuối cùng là lớn nhất, nếu các đường đi của chương trình là đúng. Các cạnh song song không thay đổi gì, vì chương trình bỏ qua cạnh thứ hai hoặc xử lý nó như cạnh thứ nhất.

*Các đường đi.* Ta chứng minh khẳng định sau bằng quy nạp theo các sự kiện của một pha. Với mỗi đỉnh ngoài $x$, hàm cho một đường đi xen kẽ $P(x)$ từ $x$ tới gốc của cây chứa nó. Nếu $x$ không phải là gốc thì $P(x)$ bắt đầu bằng cạnh của cặp ghép ở $x$. Nó đi bên trong bông hoa của $x$ tới đế, và sau đó nó chỉ qua các đỉnh đã co nằm trên đường đi trong cây từ đó tới gốc.

Lúc bắt đầu, $P(x) = x$ với mỗi gốc. Khi $u$ làm cho $v$ thành đỉnh trong và bạn cặp $w$ của $v$ thành đỉnh ngoài, $P(w)$ là $w, v$ rồi tới $P(u)$. Các đỉnh $v$ và $w$ trước đó không nằm trong rừng, nên đây là một đường đi.

Bây giờ cho cạnh $uv$ khép lại một chu trình, và cho hai đường đi về gốc gặp nhau tại đế $b$. Đường đi của các đỉnh ngoài cũ không thay đổi, và chúng cũng có dạng đã nêu đối với bông hoa mới. Cho $z$ là một đỉnh ngoài mới, ở phía của $u$. Nó vốn là đỉnh trong, và nó nằm trên đường đi trong cây từ bông hoa của $u$ tới $b$. Vậy $P(u)$ đi qua $z$, và nó tới $z$ từ bạn cặp của $z$. Hàm cho $P(z)$ gồm hai phần. Phần thứ nhất là $P(u)$ từ $u$ tới $z$, theo chiều ngược lại. Nó bắt đầu tại $z$ bằng một cạnh của cặp ghép, và nó ở trong các đỉnh đã co về phía $u$ trước $b$. Phần thứ hai là $P(v)$. Nó ở trong các đỉnh đã co về phía $v$, trong đỉnh đã co có đế $b$, và trong các đỉnh đã co sau đó. Vậy hai phần không có đỉnh chung. Phần thứ nhất kết thúc tại $u$ bằng cạnh của cặp ghép ở $u$. Cạnh $uv$ không thuộc cặp ghép, vì bạn cặp của một đỉnh ngoài là đỉnh trong hoặc nằm trong cùng bông hoa. Nếu $v$ không phải là gốc thì $P(v)$ bắt đầu bằng một cạnh của cặp ghép. Vậy $P(z)$ là xen kẽ.

Khi một cạnh $uv$ nối hai cây, $P(u)$ đi ngược, cạnh $uv$ và $P(v)$ tạo thành một đường tăng, vì hai cây không có đỉnh chung.

*Các pha.* Mỗi pha trừ pha cuối thêm một cạnh vào cặp ghép. Vậy có nhiều nhất $n/2 + 1$ pha.

*Một pha.* Phép tìm kiếm xét mỗi cạnh nhiều nhất hai lần, mỗi đầu một lần. Việc thêm hai đỉnh vào rừng cần một số bước không đổi, và nó xảy ra nhiều nhất $n/2$ lần. Một phép co đi dọc theo hai đường đi có nhiều nhất $n$ đỉnh, rồi duyệt bảng `base` một lần. Việc này cần $O(n)$ bước. Mỗi phép co làm cho ít nhất một đỉnh trong thành đỉnh ngoài, vì $u$ và $v$ có đế khác nhau. Các đỉnh trong có bạn cặp khác nhau, nên một pha làm cho nhiều nhất $n/2$ đỉnh thành đỉnh trong. Vậy có nhiều nhất $n/2$ phép co, cần tổng cộng $O(n^2)$ bước. Hàm `path` tự gọi chính nó nhiều nhất một lần cho mỗi đỉnh của đường đi, và nó chép nhiều nhất $n$ ô trong mỗi lần gọi. Vậy một đường đi cần $O(n^2)$ bước, và một pha tìm nhiều nhất hai đường đi. Tổng cộng là $O(n^2 + m)$. Khi không có cạnh song song, ta có $m \le n(n-1)/2$.
:::

D3 có một dạng ngắn của phép đếm này cho chương trình của mình. Chứng minh ở đây thêm phần các đường đi qua các bông hoa lồng nhau.

::: pitfall pit:wmat-bridge (Chỉ có đỉnh cha thì không đủ)
Một chương trình đi từ $c$ tới bạn cặp $d$ rồi tới đỉnh cha của $d$ thì hỏng trong ví dụ trên: $d$ chưa bao giờ là đỉnh trong, và nó không có đỉnh cha. Một đỉnh từng là đỉnh trong có đỉnh cha riêng, nhưng đường đi qua đỉnh cha này không bắt đầu bằng một cạnh của cặp ghép.
:::

::: check chk:wmat-time
1. Trong ví dụ, cho cạnh $de$ thay cho $ce$. Bây giờ chương trình tìm được đường tăng nào? Nó có cần cây cầu không?
2. Vì sao hai đầu mút của cạnh khép lại một chu trình có đế khác nhau?
3. Một pha làm cho 7 đỉnh thành đỉnh trong. Có bao nhiêu đỉnh ngoài khi chưa có bông hoa nào được co và có 3 cây?
4. Chương trình có thể dừng một pha ở đường tăng đầu tiên, hoặc đi tiếp và tìm thêm đường tăng. Chứng minh trên đếm theo cách nào?
:::
