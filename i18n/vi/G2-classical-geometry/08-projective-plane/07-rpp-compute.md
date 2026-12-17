---
title: Mặt phẳng xạ ảnh bằng máy tính
source: content/G2-classical-geometry/08-projective-plane/07-rpp-compute.md
source_hash: "1e104f19"
translator: agent
reviewed_by: ""
---

Tích có hướng làm cho mặt phẳng xạ ảnh dễ lập trình. Một điểm và một đường thẳng đều là một vectơ gồm ba số, và một hàm tính được cả đường nối của hai điểm lẫn giao điểm của hai đường thẳng. Gói examples/G2/projective làm điều này trên $\mathbb{F}_p$ với một số nguyên tố $p$, nơi mọi phép tính đều chính xác. Trên $\mathbb{Q}$, cùng các hàm đó hoạt động với các vectơ số nguyên, vì tích có hướng của hai vectơ số nguyên là một vectơ số nguyên.

## Đường nối và giao điểm

Một điểm $[x : y : z]$ có $p - 1$ vectơ trên $\mathbb{F}_p$. Để so sánh hai điểm, chương trình co giãn mỗi vectơ sao cho tọa độ khác không cuối cùng của nó bằng $1$. Hai vectơ cho cùng một điểm khi và chỉ khi chúng co giãn thành cùng một vectơ.

::: algorithm alg:rpp-join-meet (Đường nối và giao điểm)
1. cho hai vectơ $u$ và $v$, tính $w = u \times v$ với mỗi tọa độ lấy modulo $p$
2. nếu $w = 0$, báo rằng $u$ và $v$ là cùng một điểm, hoặc cùng một đường thẳng
3. nếu không, co giãn $w$ sao cho tọa độ khác không cuối cùng của nó bằng $1$, và trả về nó
:::

Theo @thm:rpp-join-meet, kết quả là đường thẳng qua hai điểm, hoặc điểm chung của hai đường thẳng. Phép co giãn dùng nghịch đảo modulo $p$, mà chương trình tính bằng định lý Fermat nhỏ dưới dạng $a^{p-2}$.

```go file=examples/G2/projective/projective.go region=join-meet
// Cross returns the cross product of u and v modulo P. For two distinct points
// it is the line through them; for two distinct lines it is their common
// point. It is the zero vector exactly when u and v are the same point.
func (pl Plane) Cross(u, v Vec) Vec {
    return Vec{
        pl.mod(u[1]*v[2] - u[2]*v[1]),
        pl.mod(u[2]*v[0] - u[0]*v[2]),
        pl.mod(u[0]*v[1] - u[1]*v[0]),
    }
}

// Dot returns u . v modulo P. A point x lies on a line l when Dot(l, x) = 0.
func (pl Plane) Dot(u, v Vec) int {
    return pl.mod(u[0]*v[0] + u[1]*v[1] + u[2]*v[2])
}

// Normalize scales v so that its last nonzero coordinate is 1. Two vectors
// give the same point exactly when they normalize to the same vector.
func (pl Plane) Normalize(v Vec) Vec {
    for i := 2; i >= 0; i-- {
        if pl.mod(v[i]) != 0 {
            s := pl.inv(v[i])
            return Vec{pl.mod(v[0] * s), pl.mod(v[1] * s), pl.mod(v[2] * s)}
        }
    }
    return Vec{}
}
```

Ba điểm thẳng hàng khi tích vô hướng của đường nối hai điểm trong số đó với điểm thứ ba bằng $0$. Đây là phép kiểm tra định thức của @thm:rpp-collinear-det.

## Các điểm của $\mathbf{P}^2(\mathbb{F}_p)$

Mỗi điểm có đúng một vectơ đã co giãn. Nếu $z \ne 0$, đó là $(x, y, 1)$. Nếu $z = 0$ và $y \ne 0$, đó là $(x, 1, 0)$. Còn lại là $(1, 0, 0)$.

::: algorithm alg:rpp-enumerate (Điểm và đường thẳng của mặt phẳng trên một trường nguyên tố)
1. liệt kê $(x, y, 1)$ với mọi $x, y$ trong $\mathbb{F}_p$: $p^2$ điểm của bản đồ $z \ne 0$
2. liệt kê $(x, 1, 0)$ với mọi $x$: $p$ điểm ở vô cực khác $[1 : 0 : 0]$
3. liệt kê $(1, 0, 0)$
4. dùng cùng danh sách cho các đường thẳng, và tìm các điểm trên một đường thẳng $l$ là các điểm $x$ với $l \cdot x = 0$
:::

Danh sách có $p^2 + p + 1$ phần tử, đúng như @thm:rpp-counts đòi hỏi. Các hàm Points, Lines và LineOf của gói làm theo các bước này. Các đường thẳng không cần một danh sách riêng, vì theo @sec:rpp-duality một đường thẳng có tọa độ cùng loại với một điểm.

Các phép kiểm thử kiểm tra, với $p = 2$, $3$, $5$ và $7$, rằng có $p^2 + p + 1$ điểm, mỗi đường thẳng có $p + 1$ điểm, và tích có hướng của hai điểm phân biệt bất kỳ là một đường thẳng qua cả hai. Với $p = 2$, chúng kiểm tra rằng mỗi điểm nằm trên ba đường thẳng, như trong mặt phẳng Fano.

## Kiểm tra các định lý

Một cấu hình Pappus là hai đường thẳng $\ell$ và $m$, ba điểm của $\ell$ và ba điểm của $m$, không điểm nào là điểm chung. Chương trình tính ba điểm $C_{ij}$, mỗi điểm bằng bốn tích có hướng, và kiểm tra chúng bằng định thức.

```go file=examples/G2/projective/projective.go region=pappus
// Pappus checks Pappus's theorem for the points a1, a2, a3 on one line and
// b1, b2, b3 on another, all six different from the common point. It
// returns true when the three cross points ai bj . aj bi are collinear.
func (pl Plane) Pappus(a, b [3]Vec) bool {
    x := func(i, j int) Vec {
        return pl.Cross(pl.Cross(a[i], b[j]), pl.Cross(a[j], b[i]))
    }
    return pl.Collinear(x(0, 1), x(0, 2), x(1, 2))
}
```

Phép kiểm thử chạy qua mọi cặp đường thẳng của $\mathbf{P}^2(\mathbb{F}_3)$ và $\mathbf{P}^2(\mathbb{F}_5)$, với mọi bộ ba điểm có thứ tự trên mỗi đường thẳng. Đó là $2808$ cấu hình trên $\mathbb{F}_3$ và $1674000$ cấu hình trên $\mathbb{F}_5$. Trên $\mathbb{F}_7$, nó lấy các đường thẳng $z = 0$ và $y = 0$, với $44100$ cấu hình. Định lý Pappus đúng trong mỗi cấu hình. Một phép kiểm thử thứ hai kiểm tra định lý Desargues với mọi cặp tam giác phối cảnh từ điểm $[0 : 0 : 1]$: có $2160$ cặp trên $\mathbb{F}_3$ và $612000$ cặp trên $\mathbb{F}_5$.

Các phép kiểm tra này không chứng minh điều gì mới, vì @thm:rpp-desargues và @thm:rpp-pappus bao quát mọi trường. Chúng kiểm thử chương trình. Một cuộc tìm kiếm cùng loại, khéo léo hơn rất nhiều, đã cho thấy không có mặt phẳng cấp $10$ [@lam1991].

::: check chk:rpp-compute
1. Co giãn vectơ $(2, 4, 3)$ của $\mathbb{F}_5^3$ sao cho tọa độ khác không cuối cùng của nó bằng $1$.
2. Trên $\mathbb{F}_5$, tìm đường thẳng qua các điểm $(1, 2, 1)$ và $(3, 0, 1)$ bằng @alg:rpp-join-meet.
3. Một cặp đường thẳng của $\mathbf{P}^2(\mathbb{F}_5)$ cho bao nhiêu cấu hình Pappus?
:::
