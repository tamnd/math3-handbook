---
title: Đồ thị Cayley
source: content/A3-groups/02-subgroups-cosets/03-cos-cayley-graphs.md
source_hash: "87503903"
translator: agent
reviewed_by: ""
---

Một bảng Cayley liệt kê cả $n^2$ tích của một nhóm, và với $n = 24$ thì đã có 576 ô. Một tập phần tử sinh nói được nhiều hơn với ít hơn. Vẽ một chấm cho mỗi phần tử và một mũi tên từ $x$ tới $xs$ cho mỗi phần tử sinh $s$. Kết quả là một tấm bản đồ của nhóm: một đường đi dọc theo các mũi tên từ $e$ đánh vần một từ theo các phần tử sinh, và nó kết thúc tại phần tử mà từ đó gọi tên.

## Định nghĩa

::: definition def:cos-cayley-graph (Đồ thị Cayley)
Cho $G$ là một nhóm và $S$ là một tập con của $G$. **Đồ thị Cayley** của $G$ ứng với $S$ có một đỉnh cho mỗi phần tử của $G$, và một mũi tên từ $x$ tới $xs$, mang nhãn $s$, cho mỗi $x$ thuộc $G$ và mỗi $s$ thuộc $S$.
:::

::: lean def:cos-cayley-graph
:::

Ta cho mỗi phần tử sinh một màu hoặc một kiểu nét riêng. Khi $s^2 = e$, mũi tên từ $x$ tới $xs$ và mũi tên từ $xs$ quay về $xs \cdot s = x$ đi thành cặp, và ta vẽ cặp đó thành một đoạn thẳng không có đầu mũi tên. Một đường đi từ $x$ theo các mũi tên mang nhãn $s_1, \dots, s_k$, và có thể đi ngược một mũi tên mang nhãn $s_i$ để dùng $s_i^{-1}$, sẽ kết thúc tại $x s_1^{\pm 1} \cdots s_k^{\pm 1}$. Vậy @prop:cos-words cho sự kiện đầu tiên về các đồ thị này.

::: proposition prop:cos-cayley-connected (Phần tử sinh và đồ thị liên thông)
Đồ thị Cayley của $G$ ứng với $S$, khi bỏ qua hướng của các mũi tên, là liên thông khi và chỉ khi $S$ sinh ra $G$.
:::

::: proof
Các đỉnh được nối với $e$ bởi một đường đi là các từ theo $S$, nên chúng tạo thành $\langle S \rangle$ theo @prop:cos-words. Nếu $\langle S \rangle = G$ thì mọi đỉnh được nối với $e$, và vì vậy hai đỉnh bất kỳ được nối với nhau qua $e$. Nếu đồ thị liên thông thì mọi phần tử được nối với $e$, nên $\langle S \rangle = G$.
:::

::: lean prop:cos-cayley-connected
:::

Đồ thị trông như nhau khi nhìn từ mọi đỉnh. Phép nhân bên trái với một phần tử $g$ đưa đỉnh $x$ tới $gx$ và đưa mũi tên từ $x$ tới $xs$ thành mũi tên từ $gx$ tới $gxs$, với cùng nhãn. Vậy mỗi $g$ biến toàn bộ đồ thị thành chính nó, giữ nguyên các nhãn, và nó đưa $e$ tới $g$.

## Ví dụ

Đồ thị Cayley của $\mathbb{Z}/n$ ứng với $S = \{1\}$ là một chu trình gồm $n$ mũi tên, $0 \to 1 \to \dots \to n - 1 \to 0$. Đây là chiếc đồng hồ của Chương 1, và nó cho các nhóm cyclic cái tên của chúng.

Với $D_n$ và các phần tử sinh $r$ và $s$, đặt $r^k$ trên một $n$-giác bên trong và $r^k s$ trên một đa giác bên ngoài tại cùng một góc. Các mũi tên cho $r$ đi từ $r^k$ tới $r^{k+1}$ trên $n$-giác bên trong. Trên đa giác bên ngoài chúng đi ngược lại: $(r^k s) r = r^k (s r) = r^k r^{-1} s = r^{k-1} s$, theo hệ thức $sr = r^{-1}s$ của @prop:grp-dihedral-relations. Các đoạn thẳng cho $s$ nối $r^k$ với $r^k s$. @fig:cos-cayley-dihedral cho thấy $D_6$.

::: figure fig:cos-cayley-dihedral {fig=a3-cos-cayley-dihedral width=0.55}
Đồ thị Cayley của $D_6$ ứng với các phần tử sinh $r$ (mũi tên) và $s$ (nét đứt). Các mũi tên đi ngược chiều kim đồng hồ trên lục giác bên trong gồm các phép quay và theo chiều kim đồng hồ trên lục giác bên ngoài gồm các phép phản xạ.
:::

Một nhóm có nhiều tập sinh, và mỗi tập cho một đồ thị riêng. @fig:cos-cayley-s3 vẽ $S_3$ hai lần. Với $(1\ 2\ 3)$ và $(1\ 2)$, đồ thị là đồ thị của $D_3$, hai tam giác với các mũi tên ngược chiều nhau. Với hai chuyển vị $(1\ 2)$ và $(2\ 3)$, nó là một lục giác có các cạnh lần lượt ứng với hai phần tử sinh. Một đường đi vòng quanh lục giác một lần đọc được $(1\ 2)(2\ 3)(1\ 2)(2\ 3)(1\ 2)(2\ 3) = e$, một hệ thức giữa các phần tử sinh.

::: figure fig:cos-cayley-s3 {fig=a3-cos-cayley-s3 width=0.95}
Hai đồ thị Cayley của $S_3$. Bên trái các phần tử sinh là $(1\ 2\ 3)$ (mũi tên) và $(1\ 2)$ (nét đứt). Bên phải chúng là $(1\ 2)$ (nét liền) và $(2\ 3)$ (nét đứt). Một cạnh nối $x$ với $x$ nhân phần tử sinh.
:::

Nhóm $\mathbb{Z}^2$ các cặp số nguyên với phép cộng được sinh bởi $(1, 0)$ và $(0, 1)$. Đồ thị Cayley của nó là lưới ô vuông của @fig:cos-cayley-z2. Mỗi ô vuông nhỏ của lưới đều khép kín, vì $x + (1, 0) + (0, 1) = x + (0, 1) + (1, 0)$. Trong đồ thị của $S_3$ ở bên trái @fig:cos-cayley-s3, đường đi “trước hết $(1\ 2\ 3)$, rồi $(1\ 2)$” và đường đi theo thứ tự ngược lại kết thúc tại hai đỉnh khác nhau: nhóm không abel.

::: figure fig:cos-cayley-z2 {fig=a3-cos-cayley-z2 width=0.85}
Một phần của đồ thị Cayley của $\mathbb{Z}^2$ ứng với $(1, 0)$ (mũi tên sang phải) và $(0, 1)$ (mũi tên nét đứt đi lên). Hai đường đi đậm từ $(0, 0)$ dùng cùng các bước theo các thứ tự khác nhau và kết thúc tại cùng một điểm $(2, 1)$.
:::

## Nhóm quaternion

Các quaternion của Hamilton cho một nhóm cấp 8 không phải là $D_4$.

::: definition def:cos-quaternion (Nhóm quaternion)
**Nhóm quaternion** $Q_8$ là tập $\{1, -1, i, -i, j, -j, k, -k\}$ với phép nhân cho bởi các quy tắc
$$ i^2 = j^2 = k^2 = -1, \qquad ij = k, \quad jk = i, \quad ki = j, \qquad ji = -k, \quad kj = -i, \quad ik = -j , $$ {#eq:cos-quaternion-rules}
trong đó $1$ là phần tử đơn vị, $-1$ giao hoán với mọi phần tử, $(-1)^2 = 1$, và $-x$ có nghĩa là $(-1)x$.
:::

::: lean def:cos-quaternion
:::

Từ các quy tắc này, không rõ phép nhân có tính kết hợp hay không. Một mô hình giải quyết điều đó. Lấy các ma trận $2 \times 2$ với các phần tử phức
$$ \mathbf{1} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad \mathbf{i} = \begin{bmatrix} i & 0 \\ 0 & -i \end{bmatrix}, \quad \mathbf{j} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}, \quad \mathbf{k} = \begin{bmatrix} 0 & i \\ i & 0 \end{bmatrix} , $$
trong đó $i^2 = -1$ bên trong các ma trận. Một phép tính ngắn cho $\mathbf{i}^2 = \mathbf{j}^2 = \mathbf{k}^2 = -\mathbf{1}$, $\mathbf{i}\mathbf{j} = \mathbf{k}$, $\mathbf{j}\mathbf{k} = \mathbf{i}$ và $\mathbf{k}\mathbf{i} = \mathbf{j}$, và các quy tắc còn lại suy ra từ đó. Vậy tám ma trận $\pm\mathbf{1}$, $\pm\mathbf{i}$, $\pm\mathbf{j}$, $\pm\mathbf{k}$ nhân với nhau theo các quy tắc @eq:cos-quaternion-rules. Chúng đóng với phép nhân, và phép nhân ma trận có tính kết hợp. Vậy $Q_8$ là một nhóm, một nhóm con của nhóm các ma trận phức $2 \times 2$ khả nghịch.

Trong $Q_8$ phần tử $-1$ có cấp 2, và sáu phần tử $\pm i$, $\pm j$, $\pm k$ có cấp 4, vì bình phương của chúng bằng $-1$. Vậy $Q_8$ có một phần tử cấp 2, còn $D_4$ có năm. Theo @prop:grp-isomorphism-invariants, $Q_8 \not\cong D_4$. Cả hai nhóm đều có cấp 8 và không nhóm nào abel, vì $ij = k \neq -k = ji$. Nhóm này được sinh bởi $i$ và $j$, vì $k = ij$ và $-1 = i^2$.

## Tính một nhóm con sinh bởi một tập

Đồ thị Cayley cho một thuật toán tính $\langle S \rangle$ trong một nhóm hữu hạn: bắt đầu tại $e$ và đi theo các mũi tên cho tới khi không còn gì mới xuất hiện. Đây là một phép tìm kiếm theo chiều rộng trong đồ thị. Ở Chương 1 phép tính bao đóng nhân bên trái; gói `subgroups` nhân bên phải, như các mũi tên của đồ thị, và làm việc với các chỉ số của một bảng Cayley.

::: algorithm alg:cos-closure (Nhóm con sinh bởi một tập)
1. đặt $e$ vào một danh sách $L$ và đánh dấu nó là đã gặp
2. với mỗi phần tử $x$ của $L$, theo thứ tự
3. | với mỗi phần tử sinh $g$ thuộc $S$, đặt $y = xg$
4. | | nếu $y$ chưa được gặp, đánh dấu nó và thêm nó vào cuối $L$
5. trả về $L$
:::

```go file=examples/A3/subgroups/subgroups.go region=closure
seen := map[int]bool{0: true}
found := []int{0}
for next := 0; next < len(found); next++ {
    x := found[next]
    for _, g := range gens {
        y := t[x][g] // first g, then x
        if !seen[y] {
            seen[y] = true
            found = append(found, y)
        }
    }
}
```

Mỗi phần tử của $L$ là một tích các phần tử sinh, nên $L \subseteq \langle S \rangle$. Mỗi tích $g_1 \cdots g_k$ các phần tử sinh đến được từ $g_1 \cdots g_{k-1}$ dọc theo một mũi tên, nên theo quy nạp theo $k$ nó nằm trong $L$. Vì nhóm hữu hạn, @prop:cos-finite-subgroup cho thấy các tích này tạo thành $\langle S \rangle$. Khối lượng công việc là một lần tra bảng cho mỗi cặp gồm một phần tử của $\langle S \rangle$ và một phần tử sinh.

::: check chk:cos-cayley-graphs
1. Hãy vẽ đồ thị Cayley của $\mathbb{Z}/6$ ứng với $S = \{2, 3\}$. Nó có liên thông không?
2. Trong đồ thị của $D_6$ ở @fig:cos-cayley-dihedral, hãy đi theo đường đi $r, r, s, r$ từ $e$. Đường đi kết thúc ở đâu?
3. Hãy tính $ij$, $ji$ và $(ij)^2$ trong $Q_8$.
:::
