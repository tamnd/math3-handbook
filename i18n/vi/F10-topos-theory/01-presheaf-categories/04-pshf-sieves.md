---
title: "Sàng và chân lý"
source: content/F10-topos-theory/01-presheaf-categories/04-pshf-sieves.md
source_hash: "083160b7"
translator: agent
reviewed_by: ""
---

Trong phạm trù các tập hợp, một tập con $A \subseteq X$ cũng chính là một ánh xạ $X \to \{0, 1\}$. Ánh xạ ấy đưa $x$ tới $1$ khi $x \in A$. Vậy tập $\{0, 1\}$ các giá trị chân lý phân loại các tập con của mọi tập hợp cùng một lúc. Mục này tìm tiền bó làm điều tương tự cho các tiền bó con. Các phần tử của nó là các giá trị chân lý của thế giới biến thiên.

## Giá trị chân lý của một quan hệ thuộc

Cho $A$ là một tiền bó con của $P$, và cho $x \in P(c)$. Trong Mục 1.1, với mỗi giai đoạn về sau ta đã hỏi xem hạn chế của $x$ có nằm trong $A$ không. Vậy câu trả lời cho câu hỏi “$x$ có nằm trong $A$ không?” là tập các mũi tên
$$ \chi_A(x) = \{ f \colon d \to c : x \cdot f \in A(d) \} . $$
Với Ann, tập này chứa cả hai mũi tên đi vào giai đoạn hôm nay, với Cy chỉ chứa mũi tên từ ngày mai, và với Dee không chứa mũi tên nào. Tập $\chi_A(x)$ có một tính chất không phụ thuộc vào $A$. Nếu $x \cdot f \in A$ và $g$ là một mũi tên bất kỳ đi vào nguồn của $f$, thì $x \cdot (fg) = (x \cdot f) \cdot g$ cũng nằm trong $A$. Vậy $\chi_A(x)$ đóng với phép hợp thành bên phải.

::: definition def:pshf-sieve (Sàng) {lean="none: Mathlib có các sàng dưới tên CategoryTheory.Sieve, và chương này không có liên kết với Lean"}
Cho $c$ là một vật của một phạm trù nhỏ $\mathcal{C}$. Một **sàng** trên $c$ là một tập $S$ các mũi tên có đích $c$ sao cho nếu $f \in S$ thì $fg \in S$ với mỗi $g$ mà $fg$ được xác định. Với một mũi tên $f \colon d \to c$ và một sàng $S$ trên $c$, *kéo lùi* của $S$ theo $f$ là sàng trên $d$
$$ f^* S = \{ g : fg \in S \} . $$
:::

Tập mọi mũi tên đi vào $c$ là *sàng cực đại* $\top_c$, và tập rỗng là sàng rỗng. Một sàng $S$ trên $c$ chứa $1_c$ khi và chỉ khi nó là sàng cực đại, vì $1_c \in S$ cho $f = 1_c f \in S$ với mỗi $f$. Tương tự, $f \in S$ khi và chỉ khi $f^* S$ là sàng cực đại. Kéo lùi của $\top_c$ là $\top_d$.

::: example ex:pshf-sieves (Sàng trong các ví dụ xuyên suốt)
1. Trong một tiền thứ tự có nhiều nhất một mũi tên $d \to c$, nên một sàng trên $c$ là một tập các phần tử $d \le c$. Quy tắc nói rằng nếu nó chứa $d$ thì nó chứa mỗi $e \le d$. Với xích $[n]$, các sàng trên $c$ là $\{0, \dots, k - 1\}$ với $k = 0, 1, \dots, c + 1$. Vậy có $c + 2$ sàng như thế.
2. Với một vị nhóm $M$, một sàng là một tập con $S \subseteq M$ với $sm \in S$ với mọi $s \in S$ và $m \in M$. Đó là các iđêan phải của $M$, kể cả tập rỗng. Một nhóm chỉ có hai sàng: tập rỗng và $G$, vì $s \in S$ cho $g = s (s^{-1} g) \in S$.
3. Với các đồ thị, mũi tên duy nhất đi vào $V$ là $1_V$, nên $V$ có hai sàng $\varnothing$ và $\{1_V\}$. Các mũi tên đi vào $E$ là $1_E$, $s$ và $t$. Các hợp thành duy nhất đi vào $E$ là $f 1_V = f$ và $1_E f = f$. Vậy mỗi tập các mũi tên đi từ $V$ là một sàng, và một sàng chứa $1_E$ thì chứa cả ba mũi tên. Điều này cho năm sàng trên $E$, và @fig:pshf-sieves-edge vẽ chúng.
:::

::: figure fig:pshf-sieves-edge {fig=f10-pshf-sieves-edge width=0.95}
Năm sàng trên $E$ trong phạm trù các đồ thị: sàng rỗng, $\{s\}$, $\{t\}$, $\{s, t\}$ và cả ba mũi tên. Trong mỗi ô, các mũi tên của sàng được tô màu, còn các mũi tên khác có màu xám và nét đứt. Chương trình liệt kê các tập con của $\{1_E, s, t\}$ đóng với phép hợp thành bên phải.
:::

Gói `examples/F10/sieves` lưu một phạm trù hữu hạn bằng bảng các hợp thành của nó. Một tập các mũi tên là một số mà các bit của nó đánh dấu các mũi tên. Hàm `IsSieve` kiểm tra quy tắc của @def:pshf-sieve, và `Pull` tính $f^* S$. Hàm `Sieves` liệt kê các sàng trên $c$ bằng cách kiểm tra mỗi tập các mũi tên đi vào $c$.

```go file=examples/F10/sieves/sieves.go region=sieves
// IsSieve reports whether the set S of arrows into c, as a bit mask, is
// closed under composition on the right.
func (C *Cat) IsSieve(c int, S uint64) bool {
    for f := 0; f < C.Arrows(); f++ {
        if S&(1<<f) == 0 {
            continue
        }
        if C.Cod[f] != c {
            return false
        }
        for g := 0; g < C.Arrows(); g++ {
            if fg := C.Comp[f][g]; fg != None && S&(1<<fg) == 0 {
                return false
            }
        }
    }
    return true
}

// Pull returns f*S = {g : fg ∈ S}, a sieve on the domain of f.
func (C *Cat) Pull(f int, S uint64) uint64 {
    var out uint64
    for g := 0; g < C.Arrows(); g++ {
        if fg := C.Comp[f][g]; fg != None && S&(1<<fg) != 0 {
            out |= 1 << g
        }
    }
    return out
}
```

## Tiền bó các giá trị chân lý

Các sàng trên các giai đoạn tạo thành một tiền bó $\Omega$, với $\Omega(c)$ là tập các sàng trên $c$ và $S \cdot f = f^* S$. Hai quy tắc của phép hạn chế đúng: $1_c^* S = S$, và với $g \colon e \to d$,
$$ h \in (fg)^* S \iff fgh \in S \iff gh \in f^* S \iff h \in g^* (f^* S) . $$
Các sàng cực đại tạo thành một phần tử toàn cục $\top \colon 1 \to \Omega$, vì $f^* \top_c = \top_d$.

Với một tiền bó con $A \subseteq P$, các sàng $\chi_A(x)$ tạo thành một ánh xạ giữa các tiền bó $\chi_A \colon P \to \Omega$. Thật vậy, với $f \colon d \to c$,
$$ \chi_A(x \cdot f) = \{ g : x \cdot fg \in A \} = \{ g : fg \in \chi_A(x) \} = f^* \chi_A(x) . $$
Ngoài ra $\chi_A(x)$ là sàng cực đại khi và chỉ khi $1_c \in \chi_A(x)$, tức là khi và chỉ khi $x \in A(c)$. Ta gọi $\chi_A$ là ánh xạ phân loại của $A$.

::: definition def:pshf-classifier (Bộ phân loại vật con) {lean="none: Mathlib có khái niệm này dưới tên CategoryTheory.Subobject.Classifier, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn. Một **bộ phân loại vật con** của $\mathcal{E}$ là một đơn cấu $\top \colon 1 \to \Omega$ có tính chất sau. Với mỗi đơn cấu $m \colon A \to X$ có đúng một mũi tên $\chi \colon X \to \Omega$ sao cho $A$, cùng với $m$ và $A \to 1$, là một kéo lùi của $\top$ theo $\chi$. Khi đó vật $\Omega$ là **vật các giá trị chân lý** của $\mathcal{E}$.
:::

Trong $\mathsf{Set}$, ánh xạ $\top \colon 1 \to \{0, 1\}$ chọn $1$ là một bộ phân loại vật con. Với các tiền bó, một kéo lùi của $\top$ theo $\chi$ được tính tại từng giai đoạn (@ex:pshf-limits). Vậy nó là tiền bó con $\chi^{-1}(\top)$ gồm các phần tử $x$ sao cho $\chi(x)$ là sàng cực đại, và định lý tiếp theo chỉ phải chứng minh một điều.

::: theorem thm:pshf-classifier (Tiền bó các sàng phân loại các tiền bó con) {lean="none: Mathlib có kết quả này dưới tên CategoryTheory.Presheaf.classifier, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên một phạm trù nhỏ $\mathcal{C}$, và cho $A \subseteq P$. Khi đó $\chi_A$ là ánh xạ duy nhất $\chi \colon P \to \Omega$ với $\chi^{-1}(\top) = A$. Vậy $\top \colon 1 \to \Omega$ là một bộ phân loại vật con của $\mathsf{PSh}(\mathcal{C})$. Với mỗi ánh xạ $\alpha \colon Q \to P$ ta có $\chi_A \alpha = \chi_{\alpha^{-1}(A)}$, nên song ánh $\operatorname{Sub}(P) \to \operatorname{Hom}(P, \Omega)$ là tự nhiên theo $P$.
:::

::: proof
Ở trên ta đã thấy rằng $\chi_A$ là một ánh xạ với $\chi_A^{-1}(\top) = A$. Cho $\chi \colon P \to \Omega$ là một ánh xạ thứ hai như thế, và cho $x \in P(c)$ và $f \colon d \to c$. Một sàng chứa một mũi tên $f$ đúng khi kéo lùi của nó theo $f$ là sàng cực đại. Vậy
$$ f \in \chi_c(x) \iff f^* \chi_c(x) = \top_d \iff \chi_d(x \cdot f) = \top_d \iff x \cdot f \in A(d) . $$
Bước ở giữa là tính tự nhiên của $\chi$. Vậy $\chi_c(x) = \chi_A(x)$ tại mỗi giai đoạn, và $\chi = \chi_A$.

Theo @prop:pshf-mono-epi, mỗi đơn cấu vào $P$, sai khác một đẳng cấu, là phép bao hàm của đúng một tiền bó con. Một kéo lùi của $\top$ theo $\chi$ là phép bao hàm của $\chi^{-1}(\top)$. Vậy phần đầu nói rằng $\top$ là một bộ phân loại vật con. Với $\alpha \colon Q \to P$ và $y \in Q(c)$,
$$ \chi_A(\alpha_c(y)) = \{ f : \alpha_c(y) \cdot f \in A \} = \{ f : \alpha_d(y \cdot f) \in A \} = \chi_{\alpha^{-1}(A)}(y) . $$
:::

Trong sổ tên, hôm nay là giai đoạn $1$ của $[2]$, và $f \colon 0 \to 1$ là mũi tên từ ngày mai. Có ba sàng trên $1$: $\{1_1, f\}$, $\{f\}$ và $\varnothing$. Ánh xạ phân loại của tập các thành viên đưa Ann và Bo tới $\{1_1, f\}$, Cy tới $\{f\}$ và Dee tới $\varnothing$. Đó là “bây giờ”, “ngày mai” và “không bao giờ”. Ngày mai chỉ có hai sàng $\{1_0\}$ và $\varnothing$, và phép hạn chế theo $f$ đưa “ngày mai” tới sàng $\{1_0\}$, nghĩa là “bây giờ”.

::: example ex:pshf-classify (Các giá trị chân lý của một đồ thị con)
Cho $X$ là tam giác có các đỉnh $0, 1, 2$ và các cạnh $a \colon 0 \to 1$, $b \colon 1 \to 2$ và $c \colon 2 \to 0$. Cho $A$ là đồ thị con có các đỉnh $0$ và $1$ và không có cạnh nào. Một đỉnh trong $A$ nhận giá trị $\{1_V\}$, và đỉnh $2$ nhận $\varnothing$. Cạnh $a$ không nằm trong $A$, nhưng nguồn $a \cdot s$ và đích $a \cdot t$ của nó thì nằm trong $A$. Vậy $\chi_A(a) = \{s, t\}$. Tương tự, $\chi_A(b) = \{s\}$ và $\chi_A(c) = \{t\}$. Một cạnh của $A$ sẽ nhận cả ba mũi tên. Phần bên trái của @fig:pshf-classify cho thấy các giá trị này.
:::

::: figure fig:pshf-classify {fig=f10-pshf-classify width=0.85}
(a) Đồ thị con $A$ của tam giác, được tô màu, với giá trị chân lý của mỗi đỉnh và mỗi cạnh. (b) Cùng các giá trị ấy dưới dạng một ánh xạ đồ thị $\chi_A$ vào $\Omega$, mà Mục 1.5 vẽ đầy đủ. Chương trình tính $\chi_A$ theo quy tắc $\chi_A(x) = \{ f : x \cdot f \in A \}$, kiểm tra rằng nó là một ánh xạ đồ thị, và kiểm tra rằng $\chi_A^{-1}(\top) = A$.
:::

Hàm `Classify` của gói tính $\chi_A$ theo cùng quy tắc ấy.

```go file=examples/F10/sieves/sieves.go region=classify
// Classify returns χ_A, with χ_A(x) = {f : x·f ∈ A} for x in P(c), as a
// sieve on c for each element of each P(c).
func (P *Presheaf) Classify(A Sub) [][]uint64 {
    C := P.C
    chi := make([][]uint64, len(P.Size))
    for c, n := range P.Size {
        chi[c] = make([]uint64, n)
        for x := 0; x < n; x++ {
            for f := 0; f < C.Arrows(); f++ {
                if C.Cod[f] == c && A[C.Dom[f]][P.Act[f][x]] {
                    chi[c][x] |= 1 << f
                }
            }
        }
    }
    return chi
}
```

## Vì sao là sàng

Các sàng là một phỏng đoán dựa trên các ví dụ. Thật ra không có lựa chọn nào khác. Bổ đề Yoneda quyết định các giá trị của một bộ phân loại vật con tại mỗi giai đoạn phải là gì.

::: proposition prop:pshf-omega-forced (Các giá trị chân lý là bắt buộc) {lean="none: mệnh đề so sánh mọi bộ phân loại vật con của các tiền bó với một bộ phân loại cố định, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ và cho $c$ là một vật.

1. Các sàng trên $c$ chính là các tiền bó con của $\mathsf{y}(c)$. Với $f \colon d \to c$, kéo lùi của $S$ theo $\mathsf{y}(f)$ là $f^* S$.
2. Cho $\Omega'$ là một tiền bó và $T \subseteq \Omega'$ sao cho với mỗi $P$ và mỗi $A \subseteq P$ có đúng một $\chi \colon P \to \Omega'$ với $\chi^{-1}(T) = A$. Khi đó có một đẳng cấu $\Omega' \to \Omega$ đưa $T$ lên ảnh của $\top$.
:::

::: proof
Phần 1. Một tiền bó con của $\mathsf{y}(c)$ là một tập các mũi tên $d \to c$ với mỗi $d$, đóng với phép hạn chế. Phép hạn chế trong $\mathsf{y}(c)$ là phép hợp thành bên phải, nên đây là một sàng trên $c$. Với $g \colon e \to d$ ta có $\mathsf{y}(f)(g) = fg$, nên $g$ nằm trong kéo lùi của $S$ theo $\mathsf{y}(f)$ khi và chỉ khi $fg \in S$.

Phần 2. Với mỗi $P$, ánh xạ $\Phi_P \colon \chi \mapsto \chi^{-1}(T)$ là một song ánh từ $\operatorname{Hom}(P, \Omega')$ lên $\operatorname{Sub}(P)$. Với $\alpha \colon Q \to P$ ta có $(\chi \alpha)^{-1}(T) = \alpha^{-1}(\chi^{-1}(T))$ tại mỗi giai đoạn. Hãy lấy $P = \mathsf{y}(c)$ và dùng bổ đề Yoneda. Một phần tử $\omega \in \Omega'(c)$ cho ánh xạ $\hat{\omega} \colon \mathsf{y}(c) \to \Omega'$, và $\hat{\omega}^{-1}(T)$ là một sàng trên $c$ theo phần 1. Gọi sàng ấy là $\theta_c(\omega)$. Khi đó $\theta_c$ là một song ánh $\Omega'(c) \to \Omega(c)$. Với $f \colon d \to c$ ta có $\widehat{\omega \cdot f} = \hat{\omega}\, \mathsf{y}(f)$, nên
$$ \theta_d(\omega \cdot f) = \mathsf{y}(f)^{-1}\bigl(\hat{\omega}^{-1}(T)\bigr) = f^* \theta_c(\omega) $$
theo phần 1. Vậy $\theta$ giao hoán với phép hạn chế, và nó là một đẳng cấu (@thm:fnt-componentwise-iso). Cuối cùng, $\omega \in T(c)$ khi và chỉ khi $1_c \in \hat{\omega}^{-1}(T)$, tức là khi và chỉ khi $\theta_c(\omega) = \top_c$.
:::

Vậy một thế giới các tập biến thiên có đúng một tiền bó các giá trị chân lý, sai khác một đẳng cấu. Tại giai đoạn $c$, nó chứa các tiền bó con của chính giai đoạn $c$.

::: check chk:pshf-sieves
1. Liệt kê các sàng trên mỗi vật của xích $[3]$.
2. Cho $M = \{1, e\}$ với $ee = e$. Liệt kê các sàng trên $\ast$, và tính $e^* S$ với mỗi sàng ấy.
3. Trong @ex:pshf-classify, hãy thêm cạnh $a$ vào $A$. Những giá trị chân lý nào thay đổi?
4. Vì sao kéo lùi của sàng rỗng theo một mũi tên bất kỳ là sàng rỗng?
:::
