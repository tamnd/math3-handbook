---
title: "Đếm điểm trên các số nguyên modulo m"
source: content/G13-schemes/03-schemes-and-gluing/09-schm-computing.md
source_hash: "accffa31"
translator: agent
reviewed_by: ""
---

## Mọi điểm của không gian xạ ảnh

Theo @thm:schm-local-points và định lý phần dư Trung Hoa, các điểm của $\mathbb{P}^n$ trên $\mathbb{Z}/m$ là các vectơ unimodular sai khác một phần tử khả nghịch. Một vectơ gồm các số dư là unimodular khi và chỉ khi ước chung lớn nhất của các thành phần của nó và $m$ là $1$. Vậy một chương trình có thể liệt kê các điểm mà không cần phân tích $m$ thành nhân tử.

::: algorithm alg:schm-points (Các điểm của không gian xạ ảnh trên Z/m)
*Đầu vào:* $n \ge 0$ và $m \ge 1$. *Đầu ra:* một vectơ cho mỗi điểm của $\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/m)$.

1. Duyệt mọi vectơ $v \in (\mathbb{Z}/m)^{n+1}$ theo thứ tự từ điển.
2. Nếu $v$ đã được đánh dấu hoặc $\gcd(v_0, \dots, v_n, m) \ne 1$ thì chuyển sang vectơ tiếp theo.
3. Nếu không, ghi $v$ vào đầu ra, và đánh dấu $uv$ với mọi phần tử khả nghịch $u$ của $\mathbb{Z}/m$.
:::

Mỗi lớp vectơ được ghi ra một lần, tại vectơ đầu tiên của nó. Một phần tử khả nghịch $u$ với $uv = v$ là $1$, vì $v$ là unimodular. Vậy việc đánh dấu cần một bước cho mỗi vectơ unimodular, và thời gian chạy là $O(m^{n+1})$ lượt duyệt, không kể việc tính các ước chung lớn nhất. Trong chương trình, số `code` là vectơ $v$ đọc theo cơ số $m$, và `unitsOf` liệt kê các phần tử khả nghịch.

```go file=examples/G13/gluing/gluing.go region=points
units := unitsOf(m)
seen := make([]bool, total)
var points [][]int
for code := range total {
    if seen[code] {
        continue
    }
    v, g := digits(code, n+1, m)
    if g != 1 {
        continue
    }
    points = append(points, v)
    for _, u := range units {
        seen[multiple(u, v, m)] = true
    }
}
return points
```

Chương trình và @eq:schm-count cho cùng kết quả với $n = 1, 2$ và mọi $m \le 100$:

| $m$ | $4$ | $6$ | $9$ | $12$ | $60$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| số điểm của $\mathbb{P}^1$ | $6$ | $12$ | $12$ | $24$ | $144$ | $180$ |
| số điểm của $\mathbb{P}^2$ | $28$ | $91$ | $117$ | $364$ | $11284$ | $21700$ |

## Nơi hai lát cắt gặp nhau

Một số hữu tỉ là một lát cắt của $\mathbb{P}^1_{\mathbb{Z}}$, và hai lát cắt $(a : b)$ và $(c : d)$ gặp nhau trên các số nguyên tố chia hết $\delta = ad - bc$ (@eq:schm-meet). Số mũ của $p$ trong $\delta$ cho biết chúng gần nhau đến mức nào: nó là số $r$ lớn nhất mà hai lát cắt trùng nhau trên $\mathbb{Z}/p^r$. Ta thấy điều này nhờ @lem:schm-vector-map, vì hai vectơ unimodular trên vành địa phương $\mathbb{Z}/p^r$ tỉ lệ với nhau khi và chỉ khi định thức của chúng là $0$.

::: algorithm alg:schm-sections (Các chỗ gặp nhau của hai lát cắt)
*Đầu vào:* các vectơ unimodular $(a, b)$ và $(c, d)$ trong $\mathbb{Z}^2$ với $\delta = ad - bc \ne 0$. *Đầu ra:* các số nguyên tố mà trên đó hai lát cắt gặp nhau, cùng với cấp $r$ và điểm chung.

1. Tính $\delta$ và phân tích $|\delta|$ thành nhân tử bằng phép chia thử.
2. Với mỗi lũy thừa nguyên tố $p^r$ trong $\delta$, ghi ra $p$, $r$ và điểm $(a : b)$ trên $\mathbb{F}_p$.
:::

```go file=examples/G13/gluing/gluing.go region=sections
det := a*d - b*c
det = max(det, -det)
var meetings []Meeting
for p := 2; det > 1; p++ {
    order := 0
    for det%p == 0 {
        det /= p
        order++
    }
    if order > 0 {
        meetings = append(meetings, Meeting{p, order, normal(a, b, p)})
    }
}
return meetings
```

::: example ex:schm-meetings (Một vài chỗ gặp nhau)
1. Các lát cắt $3/5$ và $2$ gặp nhau trên $7$, tại điểm $2$.
2. Các lát cắt $1/2$ và $5/3$ có $\delta = 2 \cdot 5 - 1 \cdot 3 = 7$. Chúng gặp nhau trên $7$, tại điểm $4$.
3. Các lát cắt $0$ và $24/7$ gặp nhau trên $2$ với cấp $3$, và trên $3$ với cấp $1$.
4. Các lát cắt $5$ và $\infty$ có $\delta = 1$, và chúng không bao giờ gặp nhau.
:::

Các đường đi này nằm trên mặt $\mathbb{P}^1_{\mathbb{Z}}$. Với hữu hạn lát cắt khác nhau, chỉ có hữu hạn số nguyên tố mà trên đó có chỗ gặp nhau. Trong @exr:schm-sections-meet bạn chứng tỏ rằng không lát cắt nào của $\mathbb{P}^1_{\mathbb{Z}}$ tránh được cả ba lát cắt $0$, $1$ và $\infty$.

::: check chk:schm-computing
1. Chạy @alg:schm-points bằng tay với $n = 1$ và $m = 3$. Những vectơ nào được ghi ra?
2. Điều kiện nào thay cho $\gcd(v_0, \dots, v_n, m) = 1$ nếu $m$ là một số nguyên tố?
3. Các lát cắt $1/3$ và $3$ gặp nhau ở đâu, và với những cấp nào?
4. Hai lát cắt trùng nhau trên $\mathbb{Z}/8$ và trên $\mathbb{Z}/9$. Bạn có thể nói gì về $\delta$?
:::
