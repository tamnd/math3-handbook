---
title: Trường phân rã của x⁴ − 2
source: content/A5-galois-theory/06-galois-fundamental-theorem/06-ftgt-x4-minus-2.md
source_hash: "e08005ce"
translator: agent
reviewed_by: ""
---

Trường phân rã của $x^4 - 2$ trên $\mathbb{Q}$ là phép thử tiêu chuẩn của định lý cơ bản. Nhóm của nó là nhóm nhị diện cấp 8, có mười nhóm con, và bốn trong số các nhóm con này không chuẩn tắc. Mục này tìm cả mười trường và kiểm tra phần 3 của @thm:ftgt-fundamental trên chúng.

## Nhóm

Cho $\delta = \sqrt[4]{2}$, nghiệm thực dương. Các nghiệm của $x^4 - 2$ là $\delta, i\delta, -\delta, -i\delta$, nên trường phân rã là $L = \mathbb{Q}(\delta, i)$. Theo @exr:splf-x4-minus-2, nó có bậc 8 trên $\mathbb{Q}$: trước hết $[\mathbb{Q}(\delta) : \mathbb{Q}] = 4$ theo Eisenstein, sau đó $i \notin \mathbb{Q}(\delta) \subset \mathbb{R}$. Là trường phân rã của một đa thức tách được, $L$ là Galois trên $\mathbb{Q}$ theo @thm:ftgt-galois-equiv, và $\lvert G\rvert = 8$ với $G = \operatorname{Gal}(L/\mathbb{Q})$.

Một tự đẳng cấu gửi $\delta$ tới một trong bốn nghiệm và $i$ tới $\pm i$. Như vậy có nhiều nhất 8 lựa chọn, nên mỗi lựa chọn đều xảy ra. Cho
$$ \sigma : \delta \mapsto i\delta, \ i \mapsto i, \qquad \tau : \delta \mapsto \delta, \ i \mapsto -i . $$
Khi đó $\sigma$ có cấp 4 và $\tau$, phép liên hợp phức, có cấp 2. Trên các phần tử sinh, $\tau\sigma\tau(\delta) = \tau\sigma(\delta) = \tau(i\delta) = -i\delta = \sigma^{-1}(\delta)$, và cả hai vế đều giữ cố định $i$. Vậy $\tau\sigma\tau = \sigma^{-1}$, và $G$ là nhóm nhị diện $D_4$ của @def:grp-dihedral, với các phần tử $\sigma^k$ và $\sigma^k\tau$ với $0 \le k \le 3$.

Các nghiệm nằm ở các đỉnh của một hình vuông trong $\mathbb{C}$, và $G$ tác động lên chúng như các phép đối xứng của hình vuông đó (@fig:ftgt-x4-minus-2-square). Phép quay một phần tư vòng là $\sigma$. Bốn phép phản xạ là $\tau$ và $\sigma^2\tau$, qua hai trục, và $\sigma\tau$ và $\sigma^3\tau$, qua hai đường chéo.

::: figure fig:ftgt-x4-minus-2-square {fig=a5-ftgt-x4-minus-2-square width=0.6}
Bốn nghiệm của $x^4 - 2$ ở các đỉnh của một hình vuông. Tự đẳng cấu $\sigma$ quay hình vuông một phần tư vòng. Phép liên hợp phức $\tau$ phản xạ nó qua trục thực, $\sigma^2\tau$ qua trục ảo, còn $\sigma\tau$ và $\sigma^3\tau$ qua các đường chéo.
:::

Chẳng hạn, $\sigma\tau(\delta) = \sigma(\delta) = i\delta$ và $\sigma\tau(i\delta) = \sigma(-i\delta) = \delta$. Vậy $\sigma\tau$ hoán đổi $\delta$ và $i\delta$, và nó giữ cố định tổng $(1 + i)\delta$ của chúng.

## Mười trường

::: proposition prop:ftgt-d4 (Các trường của Q(∜2, i)) {lean="none: phát biểu liệt kê các trường trung gian của một mở rộng cụ thể của Q, một phép tính mà Mathlib không thực hiện"}
Nhóm $D_4 = \langle\sigma, \tau\rangle$ có mười nhóm con, và $L = \mathbb{Q}(\delta, i)$ có mười trường trung gian. Chúng tương ứng với nhau như sau.

| cấp | nhóm con $H$ | trường $L^H$ | bậc trên $\mathbb{Q}$ | chuẩn tắc |
|---|---|---|---|---|
| 1 | $\{1\}$ | $L$ | 8 | có |
| 2 | $\langle\sigma^2\rangle$ | $\mathbb{Q}(\sqrt 2, i)$ | 4 | có |
| 2 | $\langle\tau\rangle$ | $\mathbb{Q}(\delta)$ | 4 | không |
| 2 | $\langle\sigma^2\tau\rangle$ | $\mathbb{Q}(i\delta)$ | 4 | không |
| 2 | $\langle\sigma\tau\rangle$ | $\mathbb{Q}((1 + i)\delta)$ | 4 | không |
| 2 | $\langle\sigma^3\tau\rangle$ | $\mathbb{Q}((1 - i)\delta)$ | 4 | không |
| 4 | $\langle\sigma^2, \tau\rangle$ | $\mathbb{Q}(\sqrt 2)$ | 2 | có |
| 4 | $\langle\sigma\rangle$ | $\mathbb{Q}(i)$ | 2 | có |
| 4 | $\langle\sigma^2, \sigma\tau\rangle$ | $\mathbb{Q}(i\sqrt 2)$ | 2 | có |
| 8 | $D_4$ | $\mathbb{Q}$ | 1 | có |

Cột cuối cho biết $H$ có chuẩn tắc trong $D_4$ hay không. Theo @thm:ftgt-fundamental, điều đó tương đương với việc $L^H$ là Galois trên $\mathbb{Q}$.
:::

::: proof
Trước hết là các nhóm con. Theo định lý Lagrange, cấp của chúng là 1, 2, 4 hoặc 8. Mỗi phần tử cấp 2 cho một nhóm con cấp 2. Các phần tử này là $\sigma^2$ và bốn phép phản xạ, nên có năm nhóm con như vậy. Một nhóm con cấp 4 là cyclic hoặc là một nhóm bốn Klein. Các phần tử cấp 4 duy nhất là $\sigma$ và $\sigma^3$, và chúng cho $\langle\sigma\rangle$. Một nhóm bốn Klein gồm $1$ và ba phần tử cấp 2 giao hoán với nhau. Một phép phản xạ giao hoán với $\sigma^2$, phần tử nằm ở tâm, và với phép phản xạ qua trục vuông góc, và không giao hoán với phần tử cấp 2 nào khác. Vậy các nhóm bốn Klein là $\{1, \sigma^2, \tau, \sigma^2\tau\}$ và $\{1, \sigma^2, \sigma\tau, \sigma^3\tau\}$. Cùng với $\{1\}$ và $D_4$, ta có mười nhóm con.

Với các trường, chỉ cần kiểm tra rằng mỗi trường được liệt kê được $H$ giữ cố định và có bậc $[G : H]$. Khi đó nó nằm trong $L^H$, và theo @thm:ftgt-fundamental, cả hai đều có bậc $[G : H]$ trên $\mathbb{Q}$. Xét năm nhóm con cấp 2, có chỉ số 4. Phần tử sinh $\sigma^2$ gửi $\delta \mapsto -\delta$, nên nó giữ cố định $\delta^2 = \sqrt 2$ và $i$. Trường $\mathbb{Q}(\sqrt 2, i)$ có bậc 4, vì $i$ không nằm trong trường thực $\mathbb{Q}(\sqrt 2)$. Phép phản xạ $\tau$ giữ cố định $\delta$, và $\sigma^2\tau$ giữ cố định $i\delta$. Như đã tính ở trên, $\sigma\tau$ giữ cố định $(1 + i)\delta$, và tương tự $\sigma^3\tau$ hoán đổi $\delta$ và $-i\delta$ và giữ cố định $(1 - i)\delta$. Mỗi phần tử $\delta$, $i\delta$, $(1 + i)\delta$, $(1 - i)\delta$ có một quỹ đạo gồm bốn phần tử dưới $G$, nên nó có bậc 4 theo @prop:ftgt-orbit-minpoly. Các đa thức tối tiểu là $x^4 - 2$ với hai phần tử đầu và $x^4 + 8$ với các phần tử còn lại, vì $((1 \pm i)\delta)^4 = (\pm 2i)^2 \cdot 2 = -8$.

Với các nhóm con cấp 4, có chỉ số 2: $\sigma$ giữ cố định $i$; $\sigma^2$ và $\tau$ giữ cố định $\sqrt 2 = \delta^2$; $\sigma^2$ và $\sigma\tau$ giữ cố định $i\sqrt 2 = i\delta^2$, vì $\sigma\tau(\delta^2) = (i\delta)^2 = -\sqrt 2$ và $\sigma\tau(i) = -i$. Mỗi phần tử $i$, $\sqrt 2$, $i\sqrt 2$ có bậc 2.

Cuối cùng là tính chuẩn tắc. Các nhóm con chỉ số 2 là chuẩn tắc, $\{1\}$ và $D_4$ cũng vậy. Tâm của $D_4$ là $\langle\sigma^2\rangle$, nên nó chuẩn tắc. Phép liên hợp bởi $\sigma$ cho $\sigma\tau\sigma^{-1} = \sigma^2\tau$ và $\sigma(\sigma\tau)\sigma^{-1} = \sigma^3\tau$, nên bốn nhóm con sinh bởi phép phản xạ không chuẩn tắc.
:::

@fig:ftgt-x4-minus-2-lattices vẽ hai dàn. Mười lăm cạnh của dàn các nhóm con trở thành mười lăm cạnh của dàn các trường. Một nhóm con cấp 2 nằm trong đúng những nhóm con cấp 4 chứa nó. Chẳng hạn, $\langle\tau\rangle$ chỉ nằm trong $\langle\sigma^2, \tau\rangle$, nên $\mathbb{Q}(\delta)$ chứa đúng một trường bậc hai, là $\mathbb{Q}(\sqrt 2)$. Ngược lại, $\langle\sigma^2\rangle$ nằm trong cả ba nhóm con cấp 4, nên $\mathbb{Q}(\sqrt 2, i)$ chứa cả ba trường bậc hai.

::: figure fig:ftgt-x4-minus-2-lattices {fig=a5-ftgt-x4-minus-2-lattices width=0.98}
Mười nhóm con của $D_4$ (trái) và mười trường của $\mathbb{Q}(\sqrt[4]{2}, i)$ (phải), với $\delta = \sqrt[4]{2}$. Mỗi trường nằm ở vị trí của nhóm con của nó, và các cạnh là các bao hàm chỉ số 2. Sáu nhóm con chuẩn tắc và sáu trường Galois trên $\mathbb{Q}$ được vẽ bằng màu nhấn.
:::

## Các trường liên hợp và các nhóm thương

Bốn trường không Galois chia thành hai cặp liên hợp. Theo @prop:ftgt-conjugate-fields, $\sigma$ biến trường cố định của $\langle\tau\rangle$ thành trường cố định của $\sigma\langle\tau\rangle\sigma^{-1} = \langle\sigma^2\tau\rangle$. Thật vậy, $\sigma(\mathbb{Q}(\delta)) = \mathbb{Q}(\sigma(\delta)) = \mathbb{Q}(i\delta)$. Tương tự, $\sigma((1 + i)\delta) = (i - 1)\delta = -(1 - i)\delta$, nên $\sigma$ biến $\mathbb{Q}((1 + i)\delta)$ thành $\mathbb{Q}((1 - i)\delta)$. Một trường là Galois đúng khi không có tự đẳng cấu nào di chuyển nó, và mỗi trường trong bốn trường này đều bị di chuyển.

Theo phần 3 của @thm:ftgt-fundamental, các trường con Galois có nhóm của chúng là các nhóm thương. Với $E = \mathbb{Q}(\sqrt 2, i)$,
$$ \operatorname{Gal}(E/\mathbb{Q}) \cong D_4/\langle\sigma^2\rangle \cong V_4 , $$
vì bình phương của mọi phần tử của $D_4$ nằm trong $\langle\sigma^2\rangle$. Phép thu hẹp lên $E$ gửi $\sigma$ tới ánh xạ $\sqrt 2 \mapsto -\sqrt 2$, $i \mapsto i$, và gửi $\tau$ tới $\sqrt 2 \mapsto \sqrt 2$, $i \mapsto -i$. Với $\mathbb{Q}(i)$, nhóm thương $D_4/\langle\sigma\rangle$ có cấp 2, và phép thu hẹp gửi lớp kề $\tau\langle\sigma\rangle$ tới phép liên hợp phức trên $\mathbb{Q}(i)$.

Các trường bậc 4 cũng có nhóm trên các trường con của chính chúng. Theo @prop:ftgt-galois-over-intermediate, $L/E$ là Galois với mọi trường trung gian $E$, với nhóm $\operatorname{Gal}(L/L^H) = H$. Và $\mathbb{Q}(\delta)$ là Galois trên $\mathbb{Q}(\sqrt 2)$, vì $\langle\tau\rangle$ có chỉ số 2 trong $\langle\sigma^2, \tau\rangle$ nên chuẩn tắc trong nhóm đó. Vậy một tháp các mở rộng Galois $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\delta)$ không nhất thiết Galois trên trường dưới cùng: tính chuẩn tắc của một nhóm con không có tính bắc cầu, và tính Galois cũng vậy.

## Tính dàn bằng máy

Gói của @sec:ftgt-worked tính toàn bộ tương ứng cho một nhóm được cho dưới dạng các hoán vị của các nghiệm.

::: algorithm alg:ftgt-lattice-pair (Dàn các nhóm con và dàn các trường)
1. $S \gets$ mọi nhóm con của $G$, theo @alg:cos-all-subgroups
2. với mỗi $H$ trong $S$:
3. | tìm một phần tử sinh $\beta$ của $L^H$ và $m_\beta$ theo @alg:ftgt-fixed-generator
4. | đánh dấu $H$ là chuẩn tắc nếu $gHg^{-1} = H$ với mọi $g \in G$
5. $E \gets$ các cặp $H \subset H'$ trong $S$ không có nhóm con nào nằm thực sự ở giữa
6. trả về $S$ cùng các trường, và $E$, đọc lên trên với các nhóm con và xuống dưới với các trường
:::

```go file=examples/A5/galois/galois.go region=pair
t := Table(G)
subs := subgroups.All(t) // alg:cos-all-subgroups of A3
out := make([]Field, len(subs))
for i, h := range subs {
    H := make([]perm.Perm, len(h))
    for j, k := range h {
        H[j] = G[k]
    }
    gen, m, _, err := FixedGenerator(G, H, roots, Candidates(len(roots)))
    if err != nil {
        return nil, nil, err
    }
    out[i] = Field{H: H, Normal: IsNormal(G, h), Gen: gen, Min: m}
}
return out, subgroups.Hasse(subs), nil
```

Với $x^4 - 2$, khi đánh số các nghiệm là $\delta, i\delta, -\delta, -i\delta$, các phần tử sinh là $\sigma = (0\,1\,2\,3)$ và $\tau = (1\,3)$. Các bài kiểm thử của gói kiểm tra các đa thức tối tiểu cho chín nhóm con không tầm thường. Phần lớn là các đa thức trong bảng, nhưng với $\langle\sigma^2\rangle$ phép tìm kiếm ra $\sqrt 2 + i\sqrt 2$, một nghiệm của $x^4 + 16$, và với $\langle\sigma\rangle$ nó ra $2i$. Với toàn bộ trường, nó tìm ra $(1 + 2i)\delta$, với đa thức tối tiểu
$$ x^8 + 28x^4 + 2500 . $$
Vậy $L = \mathbb{Q}((1 + 2i)\sqrt[4]{2})$, một phần tử nguyên thủy đúng như @thm:sepn-primitive-element đảm bảo.

::: check chk:ftgt-x4-minus-2
1. Phần tử nào của $D_4$ giữ cố định $(1 - i)\delta$? Đa thức tối tiểu của nó trên $\mathbb{Q}$ là gì?
2. Liệt kê các trường trung gian có bậc 2 trên $\mathbb{Q}(\sqrt 2)$.
3. Vì sao $\mathbb{Q}(i\delta)$ không Galois trên $\mathbb{Q}$? Hãy chỉ ra một tự đẳng cấu di chuyển nó.
:::
