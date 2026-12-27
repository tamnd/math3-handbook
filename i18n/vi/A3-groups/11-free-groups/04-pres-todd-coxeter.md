---
title: Liệt kê lớp kề
source: content/A3-groups/11-free-groups/04-pres-todd-coxeter.md
source_hash: "42ac375c"
translator: agent
reviewed_by: ""
---

Nhóm $\langle a, b \mid a^2, b^3, (ab)^3 \rangle$ có bao nhiêu phần tử? Định lý von Dyck cho một cận dưới: các phần tử $(1\ 2)(3\ 4)$ và $(1\ 2\ 3)$ của $A_4$ thỏa các hệ thức và sinh ra $A_4$, nên nhóm có ít nhất 12 phần tử. Để có một cận trên, ta cần liệt kê các phần tử, hoặc các lớp kề của một nhóm con, chỉ dùng các hệ thức. Todd và Coxeter đã tìm ra một phương pháp cho việc này vào năm 1936 [@toddcoxeter1936]. @fig:pres-coset-table cho thấy kết quả của nó với nhóm này.

## Bảng lớp kề

Cho $G = \langle S \mid R \rangle$ với $S$ và $R$ hữu hạn, và cho $H$ là nhóm con sinh bởi các từ $w_1, \dots, w_m$. Ta làm việc với các lớp kề phải $Hg$. Nhóm tác động lên chúng từ bên phải: lớp kề $Hg$ nhân với $x$ là $Hgx$. Ánh xạ $Hg \mapsto g^{-1} H$ là một song ánh từ các lớp kề phải tới các lớp kề trái, nên có $[G : H]$ lớp kề phải.

Với một hàng $i$ của một bảng và một từ $w = x_1 \cdots x_n$, đọc $w$ từ $i$ nghĩa là đi theo các ô $i \cdot x_1$, rồi $(i \cdot x_1) \cdot x_2$, và cứ thế. Ta viết $i \cdot w$ cho hàng mà bạn dừng lại.

::: definition def:pres-coset-table (Bảng lớp kề)
Một bảng lớp kề của $H$ trong $G = \langle S \mid R \rangle$ là một bảng có các hàng $1, \dots, N$ và một cột cho mỗi chữ cái $x \in S \cup S^{-1}$. Các ô $i \cdot x$ của nó là các hàng, và

1. $i \cdot x = j$ đúng khi $j \cdot x^{-1} = i$;
2. đọc mỗi từ quan hệ $r \in R$ từ mỗi hàng $i$ đều quay về $i$;
3. đọc mỗi $w_k$ từ hàng 1 đều quay về hàng 1;
4. mọi hàng đều là $1 \cdot u$ với một từ $u$ nào đó.
:::

Việc tìm một bảng lớp kề là **liệt kê lớp kề**. Một bảng là đồ thị Schreier của $H$ được viết thành một danh sách: vẽ một đỉnh cho mỗi hàng và một mũi tên mang nhãn $x$ từ $i$ tới $i \cdot x$. Với $H = \{e\}$, đây là đồ thị Cayley của $G$.

::: proposition prop:pres-todd-coxeter (Bảng đếm các lớp kề)
Cho một bảng lớp kề của $H$ trong $G$ có các hàng $1, \dots, N$. Giả sử mỗi hàng $i$ mang một từ $u_i$, với $u_1 = 1$, sao cho $H u_i x = H u_j$ trong $G$ mỗi khi $i \cdot x = j$. Khi đó $N = [G : H]$, và $i \mapsto H u_i$ là một song ánh từ các hàng tới các lớp kề phải của $H$.
:::

::: proof
Trước hết, việc đọc một từ $w$ từ một hàng chỉ phụ thuộc vào phần tử của $G$ mà $w$ gọi tên. Theo điều kiện 1, đọc $x x^{-1}$ từ một hàng bất kỳ đều quay về hàng đó, nên việc đọc chỉ phụ thuộc vào dạng rút gọn của $w$. Đọc $g r g^{-1}$ với $r \in R$ từ một hàng $i$ dẫn tới $j = i \cdot g$, quay về $j$ theo điều kiện 2, rồi quay về $i$. Vậy các phần tử của $\langle\langle R \rangle\rangle$ giữ cố định mọi hàng, và hai từ gọi tên cùng một phần tử của $G$ dẫn tới cùng một hàng. Do đó $G$ tác động lên các hàng từ bên phải, và theo điều kiện 3, mọi phần tử của $H$ giữ cố định hàng 1.

Ánh xạ $\beta : Hg \mapsto 1 \cdot g$ được xác định tốt: với $h \in H$, $1 \cdot (hg) = (1 \cdot h) \cdot g = 1 \cdot g$. Nó là toàn ánh theo điều kiện 4. Vậy $N \leq [G : H]$.

Ánh xạ $\alpha : i \mapsto H u_i$ là toàn ánh. Lấy $g = x_1 \cdots x_n$ và đặt $i_0 = 1$ và $i_k = i_{k-1} \cdot x_k$. Theo giả thiết, $H u_{i_k} = H u_{i_{k-1}} x_k$, nên $H u_{i_n} = H u_1 x_1 \cdots x_n = Hg$. Vậy $[G : H] \leq N$. Cả hai tập đều có $N$ phần tử, và toàn ánh $\alpha$ là một song ánh.
:::

Các từ $u_i$ ghi lại lý do mỗi hàng đại diện cho một lớp kề. Phương pháp dưới đây tạo ra chúng trong khi chạy, và nó chỉ điền một ô khi đã biết rằng đẳng thức $H u_i x = H u_j$ đúng trong $G$.

## Một lần liệt kê đầu tiên bằng tay

Cho $G = \langle a, b \mid a^2, b^2, (ab)^3 \rangle$ và $H = \langle a \rangle$. Vì $a^2 = b^2 = e$, ta có $a^{-1} = a$ và $b^{-1} = b$ trong $G$, nên ta giữ một cột cho $a$ và một cột cho $b$, và $i \cdot a = j$ cũng có nghĩa là $j \cdot a = i$.

1. Hàng 1 đại diện cho $H$, với $u_1 = 1$. Vì $a \in H$, ta có $Ha = H$, nên $1 \cdot a = 1$.
2. Ô $1 \cdot b$ còn trống. Ta định nghĩa một hàng mới $2 = 1 \cdot b$, với $u_2 = b$. Khi đó $2 \cdot b = 1$.
3. Đọc $(ab)^3 = ababab$ từ hàng 1: $1 \xrightarrow{a} 1 \xrightarrow{b} 2$, và $2 \cdot a$ còn trống. Ta định nghĩa $3 = 2 \cdot a$, với $u_3 = ba$, nên $3 \cdot a = 2$.
4. Đọc cùng từ quan hệ đó theo chiều ngược lại từ hàng 1. Chữ cái cuối là $b$, và $2 \cdot b = 1$, nên trước chữ cái cuối bạn ở hàng 2. Trước chữ cái $a$ bạn ở $2 \cdot a = 3$. Theo chiều thuận, sau $a b a$ bạn ở hàng 3. Chữ cái thứ tư $b$ phải dẫn từ hàng 3 tới hàng 3: ta suy ra $3 \cdot b = 3$.

Bây giờ mọi ô đều đã được điền:

| hàng | $a$ | $b$ |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 3 | 1 |
| 3 | 2 | 3 |

Bạn có thể kiểm tra rằng mỗi từ quan hệ, khi đọc từ mỗi hàng, đều quay về hàng đó. Ví dụ, $ababab$ từ hàng 2 đi qua $3, 3, 2, 1, 1, 2$. Vậy $[G : H] = 3$ theo @prop:pres-todd-coxeter. Vì $a^2 = e$, nhóm con $H$ có nhiều nhất 2 phần tử, và $|G| \leq 6$. Các chuyển vị $(1\ 2)$ và $(2\ 3)$ thỏa các hệ thức và sinh ra $S_3$, nên von Dyck cho $|G| \geq 6$. Do đó $G \cong S_3$. Trên các hàng, $a$ tác động như $(2\ 3)$ và $b$ như $(1\ 2)$: tác động lên các lớp kề chính là $S_3$.

## Phương pháp

Phương pháp của Todd và Coxeter lặp lại ba loại bước. Một phép định nghĩa điền một ô trống $i \cdot x$ bằng một hàng mới $j$, với từ $u_j = u_i x$. Một phép suy diễn là bước 4 ở trên: đọc một từ quan hệ từ một hàng theo chiều thuận và chiều ngược để lại một chỗ trống, và từ quan hệ lấp chỗ trống đó. Một sự trùng khớp xảy ra khi hai lần đọc gặp nhau ở hai hàng khác nhau $p \neq q$. Khi đó $H u_p = H u_q$, và ta gộp hai hàng lại. Việc gộp có thể buộc phải gộp thêm, vì khi đó $p \cdot x$ và $q \cdot x$ cũng phải trùng nhau.

::: algorithm alg:pres-todd-coxeter (Liệt kê lớp kề)
Đầu vào: một phép trình bày hữu hạn $\langle S \mid R \rangle$ và các từ $w_1, \dots, w_m$ sinh ra $H$. Đầu ra: một bảng lớp kề của $H$.

1. Bắt đầu với hàng 1 và một bảng rỗng. Đọc mỗi $w_k$ từ hàng 1, lấp các chỗ trống bằng các phép định nghĩa, các phép suy diễn và các sự trùng khớp.
2. Lấy lần lượt các hàng $c = 1, 2, \dots$. Nếu hàng $c$ đã được gộp vào một hàng trước đó, bỏ qua nó. Nếu không, đọc mỗi từ quan hệ từ hàng $c$, lấp các chỗ trống theo cùng cách. Sau đó điền mỗi ô còn trống của hàng $c$ bằng một phép định nghĩa.
3. Dừng khi không còn hàng nào. Các hàng chưa bị gộp, được đánh số theo thứ tự, tạo thành bảng.
:::

Thứ tự công việc này là chiến lược của Haselgrove, Leech và Trotter. Mỗi bước giữ tính chất của @prop:pres-todd-coxeter: một ô $i \cdot x = j$ chỉ được điền khi $H u_i x = H u_j$ đúng trong $G$. Khi phương pháp dừng, bảng thỏa các điều kiện 1 tới 4, và số hàng của nó là $[G : H]$. Khi $[G : H]$ hữu hạn, phương pháp dừng sau hữu hạn bước. Ta không chứng minh điều này, và số bước có thể lớn hơn chỉ số rất nhiều. Gói `toddcoxeter` đọc một từ từ một hàng theo cả hai chiều như sau.

```go file=examples/A3/toddcoxeter/toddcoxeter.go region=scan
f, i := c, 0        // the forward trace has reached f after i letters
b, j := c, len(w)-1 // the backward trace has reached b before letter j
for {
    for i <= j && e.table[f][col(w[i])] >= 0 {
        f = e.table[f][col(w[i])]
        i++
    }
    if i > j { // the trace closes: f and b are the same coset
        if f != b {
            e.coincidence(f, b)
        }
        return nil
    }
    for j >= i && e.table[b][col(-w[j])] >= 0 {
        b = e.table[b][col(-w[j])]
        j--
    }
    if j < i {
        e.coincidence(f, b)
        return nil
    }
    if i == j { // one gap: a deduction
        e.table[f][col(w[i])] = b
        e.table[b][col(-w[i])] = f
        return nil
    }
    if err := e.define(f, col(w[i])); err != nil {
        return err
    }
}
```

Hàm `coincidence` gộp hai hàng và mọi hàng mà việc gộp đó kéo theo, giữ lại số nhỏ hơn. Vòng lặp chính là bước 2.

```go file=examples/A3/toddcoxeter/toddcoxeter.go region=hlt
for c := 0; c < len(e.table); c++ {
    for _, r := range relators {
        if e.p[c] != c {
            break // row c was identified with an earlier row
        }
        if err := e.scan(c, r); err != nil {
            return nil, err
        }
    }
    if e.p[c] != c {
        continue
    }
    for x := 0; x < 2*k; x++ {
        if e.table[c][x] < 0 {
            if err := e.define(c, x); err != nil {
                return nil, err
            }
        }
    }
}
```

## Nhóm $A_4$

Với $G = \langle a, b \mid a^2, b^3, (ab)^3 \rangle$ và $H = \langle a \rangle$, chương trình định nghĩa bảy hàng. Một trong số đó hóa ra đại diện cho cùng lớp kề với một hàng trước đó, và còn lại sáu hàng. @fig:pres-coset-table cho thấy bảng và đồ thị Schreier của nó.

::: figure fig:pres-coset-table {fig=a3-pres-coset-table width=0.95}
(a) Bảng lớp kề của $\langle a \rangle$ trong $\langle a, b \mid a^2, b^3, (ab)^3 \rangle$. (b) Cùng bảng đó dưới dạng một đồ thị. Các mũi tên là các ô của $b$, và chúng tạo thành hai tam giác $1 \to 2 \to 3$ và $4 \to 5 \to 6$. Các đoạn thẳng là các ô của $a$, chúng đi thành cặp vì $a^2 = e$, với các khuyên tại hàng 1 và hàng 6.
:::

Đọc $(ab)^3$ từ hàng 1 trong bảng: $1 \xrightarrow{a} 1 \xrightarrow{b} 2 \xrightarrow{a} 4 \xrightarrow{b} 5 \xrightarrow{a} 3 \xrightarrow{b} 1$. Vậy $[G : \langle a \rangle] = 6$, và $|G| \leq 6 \cdot 2 = 12$. Cùng với cận dưới từ $A_4$, ta được $|G| = 12$ và $G \cong A_4$. Trên các hàng, $a$ tác động như $(2\ 4)(3\ 5)$ và $b$ như $(1\ 2\ 3)(4\ 5\ 6)$. Hai hoán vị này sinh ra một nhóm cấp 12, đó là tác động của $A_4$ lên sáu lớp kề của một nhóm con cấp 2.

## Cấp của một nhóm được trình bày

Với $H = \{e\}$, cho bởi không từ nào cả, các hàng là các phần tử của $G$, và số hàng là $|G|$. Các phép thử của gói cho các cấp sau.

| Phép trình bày | Cấp | Nhóm |
|---|---|---|
| $\langle a, b \mid a^3, b^2, abab \rangle$ | 6 | $S_3$ |
| $\langle a, b \mid a^n, b^2, abab \rangle$, $n = 4, 5, 7$ | $2n$ | $D_n$ |
| $\langle a, b \mid a^2, b^3, (ab)^3 \rangle$ | 12 | $A_4$ |
| $\langle a, b \mid a^2, b^3, (ab)^4 \rangle$ | 24 | $S_4$ |
| $\langle a, b \mid a^2, b^3, (ab)^5 \rangle$ | 60 | $A_5$ |
| $\langle a, b \mid a^4, a^2 b^{-2}, b a b^{-1} a \rangle$ | 8 | $Q_8$ |
| $\langle a, b \mid a^3, b^3, a b a^{-1} b^{-1} \rangle$ | 9 | $\mathbb{Z}/3 \times \mathbb{Z}/3$ |
| $\langle a, b \mid a b a^{-1} b^{-2}, b a b^{-1} a^{-2} \rangle$ | 1 | tầm thường |

Chương trình tìm ra các cấp, và các nhóm ở cột cuối đến từ định lý von Dyck, như với $A_4$. Các sự trùng khớp làm phần lớn công việc. Với nhóm cấp 60, chương trình định nghĩa 82 hàng, và 22 hàng trong số đó được gộp vào các hàng khác. Với nhóm tầm thường của @sec:pres-presentations, nó định nghĩa 12 hàng, và tất cả đều được gộp vào hàng 1. Với $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$, việc liệt kê không bao giờ dừng, và chương trình bỏ cuộc sau một số hàng cố định.

::: check chk:pres-todd-coxeter
1. Trong bảng của $S_3$ ở trên, đọc $b a b a$ từ hàng 1. $H b a$ là lớp kề nào?
2. Trong @fig:pres-coset-table, tìm hàng $1 \cdot b a b^{-1}$ và kiểm tra rằng $b^{-1}$ hoàn tác $b$ ở mọi hàng.
3. Vì sao việc liệt kê lớp kề trên $H = \{e\}$ không bao giờ dừng với một phép trình bày của một nhóm vô hạn?
:::
