---
title: "Tính toán"
source: content/G12-lie-groups/08-maximal-tori/09-mtor-computing.md
source_hash: "9350f717"
translator: agent
reviewed_by: ""
---

## Các góc của một phép quay

Chứng minh của @prop:mtor-angles lấy một dạng chuẩn từ A2. Với một chương trình thì có một cách ngắn hơn. Ma trận $S = \frac12(Q + Q^{\mathsf T})$ đối xứng, và nó giao hoán với $Q$. Cho $Sx = cx$ với $|x| = 1$. Vì $Q^{\mathsf T} = Q^{-1}$, điều này nói rằng $Qx + Q^{-1}x = 2cx$, nên $Q(Qx) = 2c\,Qx - x$. Vậy $Q$ giữ bất biến không gian sinh bởi $x$ và $Qx$. Nếu không gian này là một mặt phẳng, đặt $s\,y = Qx - cx$ với $|y| = 1$ và $s > 0$. Vì $c = \langle x, Qx \rangle$, vectơ $y$ vuông góc với $x$, và $c^2 + s^2 = 1$. Khi đó
$$ Qx = cx + sy , \qquad Qy = \tfrac1s\big( Q(Qx) - c\,Qx \big) = \tfrac1s\big( c\,Qx - x \big) = -sx + cy . $$ {#eq:mtor-plane}
Vậy $Q$ xoay mặt phẳng này một góc $\theta$ với $\cos\theta = c$ và $\sin\theta = s$.

::: algorithm alg:mtor-torus-form (Các mặt phẳng và các góc của một phép quay)
Đầu vào: $Q \in SO(m)$ với $m = 2n$ hoặc $m = 2n + 1$. Đầu ra: $P \in SO(m)$ và các góc với $P^{\mathsf T}QP = R(\theta_1, \dots, \theta_n)$.

1. Tìm một cơ sở trực chuẩn gồm các vectơ riêng của $\frac12(Q + Q^{\mathsf T})$. Bắt đầu với một danh sách rỗng $L$ các vectơ.
2. Lấy mỗi vectơ riêng trừ đi hình chiếu của nó lên không gian sinh bởi $L$. Cho $x$ là kết quả dài nhất, được đưa về độ dài $1$.
3. Lấy $Qx$ trừ đi hình chiếu của nó lên không gian sinh bởi $L$ và $x$. Nếu kết quả là $0$ thì $x$ sinh ra một đường thẳng và $Qx = \pm x$. Đưa $x$ vào $L$. Nếu không, đưa kết quả về độ dài $1$. Đây là $y$, và @eq:mtor-plane cho góc trong $(0, \pi)$. Đưa $x$ và $y$ vào $L$.
4. Lặp lại các bước 2 và 3 cho đến khi $L$ có $m$ vectơ.
5. Ghép các đường thẳng với $Qx = -x$ thành từng cặp, với góc $\pi$. Ghép các đường thẳng với $Qx = x$ thành từng cặp, với góc $0$. Nếu còn lại một đường thẳng, đặt nó ở cuối.
6. Viết các vectơ vào các cột của $P$. Nếu $\det P = -1$, đổi dấu cột cuối cùng. Với $m = 2n$, điều này đổi dấu $\theta_n$.
:::

Không gian sinh bởi $L$ bất biến dưới $Q$ và $Q^{\mathsf T}$ sau mỗi vòng. Vậy các phép chiếu trong bước 2 giao hoán với $S$, và mỗi kết quả là một vectơ riêng hoặc $0$. Điều này cũng đúng nếu hai góc bằng nhau, khi các vectơ riêng của $S$ không cho biết các mặt phẳng. Trong đoạn mã, `used` là $L$.

```go file=examples/G12/tori/form.go region=planes
    var used [][]float64
    for len(used) < m {
        x := largest(v, used) // of the eigenvectors, minus the part in used
        qx := apply(q, x)
        c := dot(x, qx)
        y := reduce(qx, append(used, x)) // y = sin(angle) times a unit vector
        if sin := length(y); sin > lineSine {
            y = normalize(reduce(normalize(y), append(used, x)))
            planes = append(planes, plane{x, y, math.Atan2(sin, c)})
            used = append(used, x, y)
            continue
        }
        if c > 0 {
            plus = append(plus, x)
        } else {
            minus = append(minus, x)
        }
        used = append(used, x)
    }
```

Với phép dịch vòng của @ex:mtor-shift, chương trình trả về $144^\circ$ và $72^\circ$. Với các phép quay ngẫu nhiên có cỡ nhiều nhất là $8$, ma trận $P^{\mathsf T}QP$ đúng với sai số $10^{-12}$. Điểm yếu là một góc gần $0$ hoặc $\pi$. Ở đó $y$ là một vectơ nhỏ được chia cho $\sin\theta$, và các sai số làm tròn tăng lên theo thừa số này. Chương trình coi một mặt phẳng với $\sin\theta \le 10^{-7}$ là hai đường thẳng. Trong các phép kiểm thử với các góc như vậy, sai số luôn dưới $2 \cdot 10^{-7}$, và $P$ trực giao với sai số $10^{-12}$.

## Vị trí trong tam giác

Với $U \in SU(n)$, một cơ sở trực chuẩn gồm các vectơ riêng cho các góc, nhưng các góc này chỉ được xác định sai khác các bội của $2\pi$ và thứ tự. Lớp của $U$ là một điểm của đơn hình $\theta_1 \ge \dots \ge \theta_n \ge \theta_1 - 2\pi$ với tổng $0$. Đây là @ex:mtor-su3-triangle với $n$ thay cho $3$. Để tìm điểm này, chuyển mọi góc vào $[0, 2\pi)$ và sắp xếp chúng. Tổng của chúng là $2\pi k$ với một số nguyên $k$, vì $\det U = 1$. Sau đó bớt $2\pi$ ở mỗi góc trong $k$ góc lớn nhất và sắp xếp lại. Hàm `Alcove` trong cùng tệp làm việc này.

## Một xuyến tối đại của một đại số Lie

Bây giờ giả sử $G$ chỉ được cho bởi một cơ sở của đại số Lie của nó. Theo @prop:mtor-maximal, mỗi $X \in \mathfrak{g}$ nằm trong một đại số con abel tối đại $\mathfrak{t}$. Theo @eq:mtor-root-spaces, không gian null của $\operatorname{ad} X$ là $\mathfrak{t}$ nếu không nghiệm nào bằng $0$ tại $X$. Gần như mọi phần tử đều có tính chất này.

::: proposition prop:mtor-random (Một phần tử ngẫu nhiên tìm ra xuyến) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông. Với mọi $X \in \mathfrak{g}$ ở ngoài một tập có độ đo $0$, các điều sau đúng. Không gian null $\mathfrak{t}$ của $\operatorname{ad} X$ là một đại số con abel tối đại, và các nghiệm đối với $\mathfrak{t}$ thỏa mãn $\alpha(X) \ne 0$, và $\alpha(X) \ne \pm\beta(X)$ với $\beta \ne \pm\alpha$.
:::

::: proof
Cố định một xuyến tối đại $T_0$ với đại số Lie $\mathfrak{t}_0$. Theo @thm:mtor-conjugacy và @prop:mtor-maximal, mỗi $X$ là $\operatorname{Ad}(g)H$ với $H \in \mathfrak{t}_0$, và khẳng định đúng cho $X$ khi và chỉ khi nó đúng cho $H$. Với $H$, nó chỉ sai trên các siêu phẳng của $\mathfrak{t}_0$ nơi một $\alpha$, $\alpha - \beta$ hoặc $\alpha + \beta$ nào đó bằng $0$. Các hàm tuyến tính này khác $0$, nên có hữu hạn siêu phẳng $A$ có số chiều $\dim T_0 - 1$. Các $X$ xấu nằm trong các ảnh của các ánh xạ trơn $G/T_0 \times A \to \mathfrak{g}$, $(gT_0, H) \mapsto \operatorname{Ad}(g)H$. Không gian ở bên trái có số chiều $\dim G - 1$, nên các ảnh có độ đo $0$ (@prop:pou-mini-sard).
:::

Chọn một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên. Khi đó $\operatorname{ad} X$ phản đối xứng, và $(\operatorname{ad} X)^2$ đối xứng. Với $X$ như trong @prop:mtor-random, các không gian riêng của $(\operatorname{ad} X)^2$ là $\mathfrak{t}$ và một mặt phẳng cho mỗi cặp $\pm\alpha$. Nếu $y, z$ là một cơ sở trực chuẩn của mặt phẳng này thì với $H \in \mathfrak{t}$
$$ [H, y] = a(H)z , \qquad [H, z] = -a(H)y , \qquad [H, y - iz] = ia(H)(y - iz) . $$ {#eq:mtor-real-plane}
Vậy $y - iz$ sinh ra không gian nghiệm của nghiệm $\alpha$ với $\alpha(H) = ia(H)$, và $\alpha(-iH) = a(H)$.

::: algorithm alg:mtor-maximal-torus (Một xuyến tối đại và các nghiệm của nó)
Đầu vào: một cơ sở trực chuẩn của $\mathfrak{g}$ với một tích vô hướng bất biến. Đầu ra: một cơ sở trực chuẩn $H_1, \dots, H_r$ của một đại số con abel tối đại $\mathfrak{t}$, và các số $\alpha(-iH_j)$ với mọi nghiệm.

1. Chọn các tọa độ của $X$ là các số ngẫu nhiên độc lập có phân phối chuẩn. Tính ma trận $A$ của $\operatorname{ad} X$ và các vectơ riêng của $A^2$.
2. Các vectơ riêng với trị riêng $0$ là cơ sở $H_1, \dots, H_r$ của $\mathfrak{t}$.
3. Chọn một vectơ riêng $y$ trong phần bù trực giao của mọi vectơ đã tìm được. Cho $z$ là $Ay$, được đưa về độ dài $1$.
4. Tính $a_j = \langle z, [H_j, y] \rangle$. Khi đó $(a_1, \dots, a_r)$ và $(-a_1, \dots, -a_r)$ là hai nghiệm.
5. Lặp lại các bước 3 và 4 cho đến khi dùng hết $\mathfrak{g}$.
6. Kiểm tra rằng các $H_j$ giao hoán và tổng bình phương các phần tử của $\operatorname{ad} H_j$ là $\sum_\alpha \alpha(-iH_j)^2$. Nếu không, chọn một $X$ mới.
:::

```go file=examples/G12/tori/maximal.go region=torus
    var used [][]float64
    for k, value := range values {
        if math.Abs(value) < 1e-9 { // the null space of ad X
            used = append(used, column(k))
            t.H = append(t.H, combine(column(k), basis))
        }
    }
    for len(used) < d {
        y := largest(v, used) // a unit vector of a plane that ad X keeps
        z := apply(a, y)
        scale(z, 1/length(z))
        used = append(used, y, z)
        root := make([]float64, len(t.H))
        for j, h := range t.H {
            hy := bracket(h, combine(y, basis))
            root[j] = inner(combine(z, basis), hy) // [H_j, y] = root[j] z
        }
        t.Roots = append(t.Roots, root, negative(root))
    }
```

Các số $a_j$ phụ thuộc vào $X$ ngẫu nhiên. Các số $\beta(\alpha^\vee) = 2(\beta, \alpha)/(\alpha, \alpha)$ thì không, và trong các phép kiểm thử chúng là các số nguyên với sai số $10^{-8}$. Các phép phản xạ $s_\alpha$ hoán vị tập hữu hạn $\Phi$. Một phần tử của $W$ được xác định bởi hoán vị của nó, vì $W$ giữ cố định mỗi điểm của $i\mathfrak{z}$. Vậy chương trình tìm $|W|$ bằng một phép tìm kiếm: nó bắt đầu với phần tử đơn vị và nhân với các phép phản xạ cho đến khi không có gì mới xuất hiện. Các kết quả khớp với @prop:mtor-classical.

| $\mathfrak{g}$ | $\dim\mathfrak{g}$ | Hạng | $\lvert\Phi\rvert$ | $\lvert W\rvert$ |
| --- | --- | --- | --- | --- |
| $\mathfrak{su}(2)$ | $3$ | $1$ | $2$ | $2$ |
| $\mathfrak{su}(3)$ | $8$ | $2$ | $6$ | $6$ |
| $\mathfrak{su}(4)$ | $15$ | $3$ | $12$ | $24$ |
| $\mathfrak{so}(2)$ | $1$ | $1$ | $0$ | $1$ |
| $\mathfrak{so}(4)$ | $6$ | $2$ | $4$ | $4$ |
| $\mathfrak{so}(5)$ | $10$ | $2$ | $8$ | $8$ |
| $\mathfrak{so}(6)$ | $15$ | $3$ | $12$ | $24$ |
| $\mathfrak{sp}(2)$ | $10$ | $2$ | $8$ | $8$ |
| $\mathfrak{sp}(3)$ | $21$ | $3$ | $18$ | $48$ |

Các hàng của $\mathfrak{su}(4)$ và $\mathfrak{so}(6)$ trùng nhau, và các hàng của $\mathfrak{so}(5)$ và $\mathfrak{sp}(2)$ cũng vậy. Theo @thm:lcor-low-rank, các cặp đại số Lie này đẳng cấu.

::: check chk:mtor-computing
1. Làm @alg:mtor-torus-form bằng tay cho phép dịch vòng của $\mathbb{R}^3$. Bắt đầu với $x = \frac{1}{\sqrt3}(1, 1, 1)$.
2. Tìm điểm của tam giác @eq:mtor-alcove ứng với $\operatorname{diag}(-1, -1, 1)$.
3. Bước 2 của @alg:mtor-maximal-torus trả về gì với $X = \operatorname{diag}(i, i, -2i)$ trong $\mathfrak{su}(3)$?
:::
