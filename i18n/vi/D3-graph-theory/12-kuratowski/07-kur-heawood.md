---
title: "Đồ thị trên các mặt"
source: content/D3-graph-theory/12-kuratowski/07-kur-heawood.md
source_hash: "da0fccab"
translator: agent
reviewed_by: ""
---

Một đồ thị không phẳng vẫn có thể có một hình vẽ không có điểm cắt trên một mặt khác, chẳng hạn mặt xuyến. Với các cách tô màu trên các mặt như vậy, P. J. Heawood tìm ra một cận năm 1890 [@heawood1890]. Trên mọi mặt đóng trừ chai Klein, cận của ông là câu trả lời chính xác; trên chai Klein nó cho 7, nhưng 6 màu là đủ. Với mặt cầu, cận này là định lý bốn màu, điều mà lập luận của ông không chứng minh được. Mục này mô tả các hình vẽ trên mặt bằng một đối tượng tổ hợp, hệ quay. Nó không cần tôpô nào ngoài các định nghĩa.

## Hệ quay

Vẽ một đồ thị trong mặt phẳng, và nhìn các cạnh tại một đỉnh $v$ theo thứ tự ngược chiều kim đồng hồ. Các thứ tự này, mỗi thứ tự cho một đỉnh, đã xác định các mặt. Đi dọc một cạnh từ $u$ tới $v$, và tại $v$ rẽ sang cạnh đứng ngay sau $vu$ trong thứ tự tại $v$. Một cách đi như vậy chạy quanh một mặt, với mặt đó ở phía bên phải.

::: definition def:kur-rotation-system (Hệ quay)
Một **hệ quay** của một đồ thị $G$ là một cách chọn một thứ tự vòng của $N(v)$ cho mỗi đỉnh $v$. Một [cạnh định hướng]{.idx} là một cạnh có hướng, $(u, v)$ với một cạnh $uv$. Cạnh định hướng sau $(u, v)$ là $(v, w)$, trong đó $w$ đứng sau $u$ trong thứ tự vòng tại $v$. Một **đường đi mặt** là một chu trình các cạnh định hướng theo quy tắc này. Ta viết $f$ cho số đường đi mặt.
:::

::: lean def:kur-rotation-system
:::

Quy tắc này là một hoán vị của các cạnh định hướng: cạnh định hướng trước $(v, w)$ là $(u, v)$, trong đó $u$ đứng trước $w$ tại $v$. Vậy mỗi cạnh định hướng nằm trong đúng một đường đi mặt. @alg:kur-faces đi theo quy tắc này.

::: algorithm alg:kur-faces (Dò mặt)
Đầu vào: một hệ quay của một đồ thị.

1. đánh dấu mọi cạnh định hướng là chưa dùng
2. với mỗi cạnh định hướng chưa dùng $d$: đi theo quy tắc từ $d$ cho đến khi quay lại $d$, đánh dấu các cạnh định hướng trên đường đi là đã dùng, và trả về chúng như một đường đi mặt
:::

Hàm `Faces` trong `examples/D3/planarity` lưu vị trí của mỗi đỉnh kề trong thứ tự vòng, nên mỗi bước mất thời gian hằng số trung bình:

```go file=examples/D3/planarity/planarity.go region=faces
used := make([]map[int]bool, n)
for v := range used {
    used[v] = make(map[int]bool)
}
var faces [][][2]int
for u := range r {
    for _, v := range r[u] {
        if used[u][v] {
            continue
        }
        var face [][2]int
        for a, b := u, v; !used[a][b]; {
            used[a][b] = true
            face = append(face, [2]int{a, b})
            w := r[b][(pos[b][a]+1)%len(r[b])] // the neighbour after a around b
            a, b = b, w
        }
        faces = append(faces, face)
    }
}
```

Lấy $K_4$ với các đỉnh $0, 1, 2, 3$. Các thứ tự $0: (1, 2, 3)$, $1: (0, 3, 2)$, $2: (0, 1, 3)$, $3: (0, 2, 1)$ đến từ một hình vẽ phẳng, và chúng cho 4 đường đi mặt độ dài 3. Nếu thay vào đó mọi đỉnh liệt kê các đỉnh kề theo thứ tự tăng, đường đi mặt từ $(0, 1)$ là $(0,1), (1,2), (2,3), (3,0)$, và 8 cạnh định hướng còn lại tạo thành một đường đi mặt độ dài 8. Vậy $f = 2$ với hệ quay này.

## Giống

Một hình vẽ của một đồ thị liên thông trong mặt phẳng có $n - m + f = 2$ mặt theo công thức Euler. Với các hệ quay khác, $n - m + f$ nhỏ hơn, và nó giảm theo từng bước 2.

::: theorem thm:kur-genus-integer (Bất đẳng thức Euler cho hệ quay) {lean="none: needs rotation systems and counts of faces; the proof is long"}
Với một hệ quay của một đồ thị liên thông, $2 - n + m - f$ là một số chẵn và ít nhất 0.
:::

::: proof
Ta đếm một đỉnh cô lập như một đường đi mặt riêng, và ta chứng minh rằng $\Phi = n - m + f - 2c$ là số chẵn và nhiều nhất 0, trong đó $c$ là số thành phần. Với một đồ thị liên thông, đây là khẳng định. Xóa một cạnh $uv$ khỏi hệ quay, tức là xóa $v$ khỏi thứ tự tại $u$ và $u$ khỏi thứ tự tại $v$. Cho $d = (u, v)$ và $d' = (v, u)$. Cạnh định hướng trước $d$ bây giờ đi tiếp tới cạnh định hướng sau $d'$, và cạnh định hướng trước $d'$ đi tiếp tới cạnh định hướng sau $d$. Mọi bước khác giữ nguyên.

Nếu $d$ và $d'$ nằm trong hai đường đi mặt khác nhau, hai đường đi này nhập thành một, và $f$ giảm 1. Ở đây $uv$ không phải là cầu, vì một đường đi rời đi dọc theo một cầu phải quay lại dọc theo nó. Vậy $\Phi$ không đổi. Nếu $d$ và $d'$ nằm trong một đường đi $d, A, d', B$, nó tách thành hai đường đi $A$ và $B$, và $f$ tăng 1. Khi đó $\Phi$ tăng 2, hoặc giữ nguyên khi $uv$ là một cầu và $c$ tăng 1. Khi mọi cạnh đã bị xóa, $\Phi = n - 0 + n - 2n = 0$. Vậy lúc đầu $\Phi$ là số chẵn và nhiều nhất 0.
:::

::: definition def:kur-genus (Giống)
**Giống** của một hệ quay của một đồ thị liên thông là $g = (2 - n + m - f)/2$. Giống $\gamma(G)$ của một đồ thị liên thông $G$ là giống nhỏ nhất của các hệ quay của nó.
:::

::: lean def:kur-genus
:::

Dán một đa giác vào mỗi đường đi mặt của một hệ quay có giống $g$. Kết quả là một mặt đóng, một mặt cầu với $g$ quai, và đồ thị nằm trên nó không có điểm cắt. Các hệ quay có giống 0 là các hình vẽ trong mặt phẳng, và một đồ thị liên thông là phẳng khi và chỉ khi $\gamma(G) = 0$. Ta không chứng minh các sự kiện này từ tôpô. Chứng minh hình thức của G. Gonthier cho định lý bốn màu lấy chính phương trình $n - m + f = 2$ làm định nghĩa của một bản đồ phẳng [@gonthier2008], và Mục 8 quay lại điều này.

Hệ quay của $K_4$ với các thứ tự tăng có $g = (2 - 4 + 6 - 2)/2 = 1$, nên nó nằm trên mặt xuyến. Các phép kiểm thử trong `examples/D3/planarity` thử mọi hệ quay của $K_5$, $K_{3,3}$ và đồ thị Petersen, và tìm được giống 1 cho mỗi đồ thị.

Cận của @prop:planar-edge-bound mở rộng cho mọi mặt. Trong một đồ thị đơn liên thông với $n \ge 3$ đỉnh, mỗi đường đi mặt có độ dài ít nhất 3. Vậy $3f \le 2m$, và $n - m + 2m/3 \ge 2 - 2g$ cho
$$ m \le 3(n - 2 + 2g) . $$ {#eq:kur-genus-edges}
Do đó $\gamma(G) \ge (m - 3n + 6)/6$ với mỗi đồ thị như vậy.

## Cận Heawood

Với một số nguyên $g \ge 0$, số
$$ H(g) = \left\lfloor \frac{7 + \sqrt{1 + 48 g}}{2} \right\rfloor $$ {#eq:kur-heawood}
là **số Heawood** của $g$. Như vậy $H(0) = 4$, $H(1) = 7$, $H(2) = 8$ và $H(3) = 9$. Số $h = H(g)$ là số nguyên lớn nhất với $(h - 3)(h - 4) \le 12 g$.

::: theorem thm:kur-heawood (Định lý Heawood) {lean="none: needs graphs on surfaces and Euler's formula for them"}
Cho $g \ge 1$, và cho $G$ là một đồ thị mà mọi thành phần của nó có giống nhiều nhất $g$. Khi đó $\chi(G) \le H(g)$.
:::

::: proof
Cho $h = \chi(G)$, và giả sử $h \ge 8$; nếu không thì $h \le 7 = H(1) \le H(g)$. Một thành phần nào đó của $G$ có sắc số $h$, và nó chứa một đồ thị con $h$-tới hạn $G'$, đồ thị này liên thông. Thu hẹp một hệ quay có giống nhiều nhất $g$ của thành phần đó về $G'$. Theo chứng minh của @thm:kur-genus-integer, việc xóa cạnh và đỉnh không làm giảm $\Phi$, nên phép thu hẹp có giống nhiều nhất $g$. Theo @thm:vcol-critical-degree mọi đỉnh của $G'$ có bậc ít nhất $h - 1$. Với $n$ và $m$ của $G'$ và @eq:kur-genus-edges,
$$ (h - 1)\, n \le 2m \le 6n - 12 + 12 g , \qquad \text{nên} \qquad h - 7 \le \frac{12 g - 12}{n} \le \frac{12 g - 12}{h} , $$
vì $n \ge h$ và $12 g - 12 \ge 0$. Do đó $h^2 - 7h + 12 \le 12 g$, tức là $(h - 3)(h - 4) \le 12 g$, và $h \le H(g)$.
:::

Với $g = 0$ bước cuối không đúng, vì $12 g - 12 < 0$, và cận $H(0) = 4$ là định lý bốn màu. Vậy trong các mặt cầu với $g$ quai, trường hợp $g = 0$ là trường hợp duy nhất mà lập luận của Heawood không chạm tới sự thật.

::: corollary cor:kur-k7-torus (Bảy màu trên mặt xuyến) {lean="none: needs graphs on the torus; the drawing of K_7 is explicit but long"}
Các đồ thị trên mặt xuyến 7-tô màu được, và $K_7$ nằm trên mặt xuyến.
:::

::: proof
Khẳng định thứ nhất là @thm:kur-heawood với $H(1) = 7$. Với khẳng định thứ hai, lấy các đỉnh $0, \dots, 6$ và thứ tự vòng $i + 1, i + 5, i + 4, i + 6, i + 2, i + 3$ tại $i$, modulo 7. @alg:kur-faces cho 14 đường đi mặt, tất cả có độ dài 3, và $g = (2 - 7 + 21 - 14)/2 = 1$.
:::

@fig:kur-torus vẽ hệ quay này trên một hình vuông có các cạnh đối diện được dán lại, đó là mặt xuyến. Vậy 7 là câu trả lời chính xác cho mặt xuyến. G. Ringel và J. W. T. Youngs hoàn thành việc tính giống của các đồ thị đầy đủ năm 1968 [@ringel1968].

::: theorem thm:kur-ringel-youngs (Giống của $K_n$) {lean="none: needs graphs on surfaces; the proof is very long"}
Với $n \ge 3$, $\gamma(K_n) = \lceil (n - 3)(n - 4)/12 \rceil$.
:::

Với $h = H(g)$ ta có $(h - 3)(h - 4) \le 12 g$, nên $K_h$ có giống nhiều nhất $g$ và cần $h$ màu. Do đó $H(g)$ là cận chính xác với mỗi $g \ge 1$, như @fig:kur-heawood cho thấy.

::: figure fig:kur-torus {fig=d3-kur-torus width=0.55}
$K_7$ trên mặt xuyến. Các cạnh đối diện của hình vuông được dán lại. Đỉnh $i$ nằm tại điểm $(i/7, 3i/7)$, lấy modulo 1. Các cạnh chạy theo ba hướng $(1, 3)/7$, $(2, -1)/7$ và $(3, 2)/7$, và 14 mặt là tam giác. Hai đỉnh bất kỳ đều kề nhau, nên cần 7 màu.
:::

::: figure fig:kur-heawood {fig=d3-kur-heawood width=0.7}
Số Heawood $H(g)$ với $g = 0, 1, \dots, 10$ (các chấm), nằm dưới đường cong $(7 + \sqrt{1 + 48g})/2$. Với $g \ge 1$, nó là sắc số lớn nhất của một đồ thị có giống $g$. Tại $g = 0$, cận 4 cần định lý bốn màu.
:::

::: check chk:kur-heawood
1. Tính $H(4)$ và $H(5)$.
2. Dùng @eq:kur-genus-edges để chỉ ra rằng $K_8$ không nằm trên mặt xuyến.
3. Một hệ quay của một đồ thị liên thông với 10 đỉnh và 20 cạnh có 8 đường đi mặt. Giống của nó là bao nhiêu?
:::
