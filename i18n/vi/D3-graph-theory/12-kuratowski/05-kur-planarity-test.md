---
title: "Một phép kiểm tra tính phẳng"
source: content/D3-graph-theory/12-kuratowski/05-kur-planarity-test.md
source_hash: "54e5ed31"
translator: agent
reviewed_by: ""
---

Một **kiểm tra tính phẳng** là một thuật toán quyết định một đồ thị có phẳng hay không. Một phép kiểm tra tốt cũng cho một bằng chứng cho câu trả lời của nó: một hình vẽ khi đồ thị phẳng, và một đồ thị con Kuratowski khi nó không phẳng. Mục này đưa ra phép kiểm tra của G. Demoucron, Y. Malgrange và R. Pertuiset [@demoucron1964]. Nó vẽ đồ thị từng đường đi một và không bao giờ quay lui một bước nào.

## Mảnh

::: definition def:kur-fragment (Mảnh)
Cho $H$ là một đồ thị con của $G$. Một **mảnh** của $G$ đối với $H$ thuộc một trong hai loại. Nó hoặc là một cạnh của $G$ không thuộc $H$ nhưng có cả hai đầu mút trong $H$, hoặc là một thành phần $D$ của $G - V(H)$ cùng với các cạnh từ $D$ tới $H$ và các đầu mút của chúng. Các đỉnh của một mảnh nằm trong $H$ là các **điểm gắn** của nó. Nếu $H$ đã được vẽ, một mặt của $H$ là [chấp nhận được]{.idx} với một mảnh khi mọi điểm gắn của mảnh nằm trên biên của mặt đó.
:::

::: lean def:kur-fragment
:::

Mỗi cạnh của $G$ nằm ngoài $H$ thuộc đúng một mảnh. Trong một hình vẽ của $G$ mở rộng hình vẽ của $H$, một mảnh $B$ chỉ gặp $H$ tại các điểm gắn của nó, nên $B$ nằm trong một mặt của $H$, và mặt này chấp nhận được với $B$. Hai mảnh trong cùng một mặt không được cản trở nhau. Cho $C$ là một chu trình. Hai mảnh đối với $C$ [chồng nhau]{.idx} nếu chúng có ba điểm gắn chung, hoặc nếu chúng có các điểm gắn xen kẽ. Trường hợp thứ hai nghĩa là có các điểm gắn $a_1, b_1$ của mảnh thứ nhất và $a_2, b_2$ của mảnh thứ hai, bốn đỉnh khác nhau, theo thứ tự $a_1, a_2, b_1, b_2$ quanh $C$.

::: proposition prop:kur-fragments-conflict (Các mảnh chồng nhau) {lean="none: needs plane drawings and the Jordan curve theorem"}
Cho $C$ là một chu trình trong một đồ thị phẳng đã vẽ. Hai mảnh đối với $C$ cùng nằm bên trong $C$ thì không chồng nhau.
:::

::: proof
Trước hết giả sử các điểm gắn xen kẽ theo thứ tự $a_1, a_2, b_1, b_2$. Mảnh $B_1$ có một đường đi $P_1$ từ $a_1$ tới $b_1$. Theo sự kiện 2 của @thm:kur-plane-facts, $P_1$ chia phần bên trong của $C$ trong hình vẽ của $C \cup P_1$ thành hai mặt, một mặt có $a_2$ và một mặt có $b_2$ trên biên. Một đường đi trong $B_2$ từ $a_2$ tới $b_2$ tránh $P_1$, nên nó ở trong một trong hai mặt này và không thể tới được cả hai đầu mút, một mâu thuẫn.

Tiếp theo giả sử $B_1$ và $B_2$ có ba điểm gắn chung $a, b, c$. Không mảnh nào là một cạnh, nên @lem:kur-tripod cho một đỉnh $z_i$ của $B_i$ không nằm trên $C$ với ba đường đi trong $B_i$ tới $a$, $b$ và $c$ chỉ gặp nhau tại $z_i$. Chỉ giữ $C$, $B_1$ và $B_2$ của hình vẽ, và đặt một đỉnh mới $z$ bên ngoài $C$, nối với $a$, $b$ và $c$. Kết quả là một đồ thị phẳng đã vẽ có một phép chia nhỏ của $K_{3,3}$, với các phần $\{a, b, c\}$ và $\{z_1, z_2, z\}$. Điều này mâu thuẫn với @cor:col-k5-k33.
:::

Vậy trong một hình vẽ của $G$, các mảnh đối với một chu trình $C$ đi về hai phía, và các mảnh chồng nhau đi về các phía khác nhau. @fig:kur-fragments cho thấy hai trường hợp. Trong (b) ba mảnh chồng nhau từng đôi một, và hai phía là không đủ.

::: figure fig:kur-fragments {fig=d3-kur-fragments width=0.8}
Các mảnh đối với một lục giác $C$. (a) Các dây cung $B_1$ và $B_2$ chồng nhau, và mảnh $B_3$, có một đỉnh trong, không chồng với mảnh nào. Một hình vẽ đặt $B_2$ bên ngoài $C$ và $B_1$, $B_3$ bên trong. (b) Ba đường chéo dài chồng nhau từng đôi một, nên không có hình vẽ nào. Đồ thị này là $K_{3,3}$.
:::

## Thuật toán

Trước hết ta kiểm tra các đồ thị 2-liên thông. Một đồ thị 2-liên thông không phải là chu trình có một chu trình và một số mảnh, và mỗi mảnh có ít nhất hai điểm gắn.

::: algorithm alg:kur-dmp (Phép kiểm tra của Demoucron, Malgrange và Pertuiset)
Đầu vào: một đồ thị 2-liên thông $G$ với $n \ge 3$ đỉnh.

1. nếu $G$ có nhiều hơn $3n - 6$ cạnh, trả về "không phẳng"
2. cho $H$ là một chu trình của $G$, vẽ với hai mặt
3. trong khi $H \ne G$:
4. tìm các mảnh của $G$ đối với $H$, và các mặt chấp nhận được của mỗi mảnh
5. nếu có một mảnh không có mặt chấp nhận được nào, trả về "không phẳng"
6. nếu có một mảnh chỉ có một mặt chấp nhận được, chọn mảnh đó và mặt đó; nếu không, chọn một mảnh $B$ bất kỳ và một mặt chấp nhận được $F$ bất kỳ
7. chọn một đường đi $P$ trong $B$ giữa hai điểm gắn, vẽ $P$ trong $F$, và đặt $H := H \cup P$
8. trả về hình vẽ của $H$
:::

Đường đi $P$ ở bước 7 chia $F$ thành hai mặt, mà biên của chúng ta biết theo sự kiện 2 của @thm:kur-plane-facts. Vậy chương trình không bao giờ vẽ: nó giữ một danh sách các mặt, mỗi mặt là một chu trình các đỉnh, và thay $F$ bằng hai danh sách ngắn hơn. @fig:kur-dmp chạy thuật toán trên khối lập phương.

::: figure fig:kur-dmp {fig=d3-kur-dmp width=1.0}
@alg:kur-dmp trên khối lập phương. Đồ thị $H$ vẽ đậm, và phần còn lại của khối lập phương vẽ nét đứt. (a) $H$ là một chu trình độ dài 4. Mảnh duy nhất có mặt trong và mặt ngoài là các mặt chấp nhận được, và thuật toán chọn mặt trong. (b) Sau một đường đi, mảnh còn lại có một mặt chấp nhận được, được tô bóng. (c) Hình vẽ cuối cùng.
:::

Trọng tâm của chương trình là vòng lặp từ bước 3 tới bước 7. Ở đây `faces` giữ các mặt của $H$ dưới dạng danh sách các đỉnh, và hàm `split` cắt một mặt dọc theo một đường đi:

```go file=examples/D3/planarity/planarity.go region=dmp
for len(edgeH) < m {
    frags := fragments(adj, inH, edgeH)
    best, bestFaces := -1, []int(nil)
    for i, fr := range frags {
        var ok []int // the admissible faces of fr
        for j, f := range faces {
            if containsAll(f, fr.att) {
                ok = append(ok, j)
            }
        }
        if len(ok) == 0 {
            return nil, false // a fragment with no admissible face: G is not planar
        }
        if best == -1 || len(ok) == 1 && len(bestFaces) > 1 {
            best, bestFaces = i, ok
        }
    }
    fr, j := frags[best], bestFaces[0]
    p := fragmentPath(adj, inH, fr)
    f1, f2 := split(faces[j], p) // the path cuts face j into two faces
    faces[j] = f1
    faces = append(faces, f2)
    addPath(p)
}
```

::: theorem thm:kur-dmp (Tính đúng của phép kiểm tra) {lean="none: a statement about a planarity test algorithm"}
@alg:kur-dmp dừng sau ít hơn $m$ vòng lặp. Nó trả về một hình vẽ của $G$ nếu $G$ phẳng, và "không phẳng" trong trường hợp ngược lại.
:::

::: proof
Mỗi vòng thêm ít nhất một cạnh vào $H$, nên vòng lặp kết thúc. Một hình vẽ mà thuật toán trả về là một hình vẽ của $G$, vì cuối cùng $H = G$. Bước 1 đúng theo @prop:planar-edge-bound. Còn phải chỉ ra rằng một $G$ phẳng không bao giờ tới câu trả lời "không phẳng" ở bước 5.

Gọi hình vẽ của $H$ là tốt nếu có một hình vẽ của $G$ có cùng các mặt trên $H$. Chu trình đầu tiên là tốt, vì mọi chu trình trong một hình vẽ đều có phần bên trong và phần bên ngoài. Giả sử $H$ tốt, với một hình vẽ $\tilde G$ của $G$. Khi đó mỗi mảnh nằm trong một mặt chấp nhận được trong $\tilde G$, nên bước 5 không dừng. Nếu $B$ có một mặt chấp nhận được $F$, thì $B$ nằm trong $F$ trong $\tilde G$, và $H \cup P$ lại tốt. Nếu mọi mảnh có ít nhất hai mặt chấp nhận được, một mảnh $B$ có thể nằm trong một mặt $F' \ne F$ trong $\tilde G$. Khi đó ta có thể đổi chỗ các mảnh của $\tilde G$ trong $F$ và $F'$ mà nhận cả hai mặt này là mặt chấp nhận được. Việc này chuyển $B$ vào $F$ và cho một hình vẽ của $G$, nên $H \cup P$ tốt. Chi tiết của phép đổi chỗ này có trong [@bondymurty1976, Section 9.8].
:::

Một chương trình trực tiếp tìm lại các mảnh ở mỗi vòng. Với $m \le 3n - 6$ có $O(n)$ vòng, và mỗi vòng cần $O(n^2)$ bước để so sánh các điểm gắn với các mặt, nên phép kiểm tra chạy trong $O(n^3)$ bước. Cách ghi chép tốt hơn cho $O(n^2)$. J. Hopcroft và R. Tarjan tìm ra một phép kiểm tra chạy trong $O(n)$ bước [@hopcroft1974].

Một đồ thị phẳng khi và chỉ khi mỗi khối của nó phẳng. Thật vậy, hai hình vẽ có chung một đỉnh $x$ có thể được dán lại, như trong chứng minh của @lem:kur-three-connected-reduction. Vậy hàm `Embed` tách đồ thị thành các khối, chạy phép kiểm tra trên mỗi khối, và nối các hình vẽ tại các đỉnh cắt.

## Một chứng chỉ cho câu trả lời "không phẳng"

Một hình vẽ cho bởi các mặt của nó dễ kiểm tra: dò các mặt và kiểm tra công thức Euler, như trong @def:kur-rotation-system. Câu trả lời "không phẳng" cũng cần một bằng chứng, và định lý Kuratowski nói rằng một bằng chứng như vậy luôn tồn tại.

::: corollary cor:kur-certificate (Có thể tìm đồ thị con Kuratowski) {lean="none: rests on Kuratowski's theorem"}
Cho $G$ là một đồ thị không phẳng. Bỏ từng cạnh của $G$ một, và đặt lại cạnh đó ngay nếu phần còn lại phẳng. Các cạnh còn lại tạo thành một đồ thị con Kuratowski của $G$.
:::

::: proof
Cho $K$ là đồ thị con còn lại. Nó không phẳng, vì mỗi bước giữ một đồ thị không phẳng. Với mỗi cạnh $e$ của $K$, đồ thị tại lúc kiểm tra $e$ trở thành phẳng khi không có $e$, và $K - e$ là một đồ thị con của đồ thị đó. Vậy $K - e$ phẳng với mỗi cạnh $e$ của $K$. Theo @thm:kur-kuratowski, $K$ có một đồ thị con Kuratowski $K'$. Nếu $K'$ thiếu một cạnh $e$ của $K$, thì $K'$ sẽ là một đồ thị con của đồ thị phẳng $K - e$. Vậy $K'$ có mọi cạnh của $K$.
:::

::: algorithm alg:kur-certificate (Một đồ thị con Kuratowski)
Đầu vào: một đồ thị $G$ không phẳng.

1. với mỗi cạnh $e$ của $G$: nếu $G - e$ không phẳng, đặt $G := G - e$
2. trả về các cạnh của $G$
:::

Việc này cần $m$ lần chạy phép kiểm tra, và vòng lặp chỉ có ba dòng trong `examples/D3/planarity`:

```go file=examples/D3/planarity/planarity.go region=certificate
for _, e := range g.Edges() {
    k := [2]int{min(e[0], e[1]), max(e[0], e[1])}
    delete(keep, k)
    if planar() {
        keep[k] = true // e is needed: without it the rest is planar
    }
}
```

Các phép kiểm thử chạy chương trình trên mọi đồ thị có nhiều nhất 6 đỉnh. Sai khác một phép đẳng cấu, có 156 đồ thị 6 đỉnh, và 142 đồ thị trong số đó phẳng. Mỗi câu trả lời đi kèm chứng chỉ của nó, và các phép kiểm thử kiểm tra chứng chỉ đó: các mặt của mỗi hình vẽ thỏa mãn công thức Euler, và mỗi đồ thị con Kuratowski là một phép chia nhỏ của $K_5$ hoặc $K_{3,3}$. Với đồ thị Petersen, chương trình tìm ra một phép chia nhỏ của $K_{3,3}$, như trong @fig:kur-subdivision.

::: check chk:kur-planarity-test
1. $K_4$ có những mảnh nào đối với một chu trình độ dài 4, và mỗi mảnh có bao nhiêu mặt chấp nhận được?
2. Vì sao mỗi mảnh của một đồ thị 2-liên thông có ít nhất hai điểm gắn?
3. @alg:kur-certificate cần bao nhiêu lần chạy phép kiểm tra cho $K_{3,3}$ thêm một cạnh?
:::
