---
title: "Hệ T của Gödel"
source: content/F7-type-theory/08-inductive-types/01-indt-system-t.md
source_hash: "525e5434"
translator: agent
reviewed_by: ""
---

Chương 2 kết thúc với một phép tính thêm các số tự nhiên và một hàm đệ quy nguyên thủy vào phép tính λ có kiểu đơn giản (@sec:stlc-expressive). Gödel dùng nó năm 1958 để diễn giải số học [@godel1958]. Hàm đệ quy nguyên thủy của nó là trường hợp của ℕ trong lược đồ của @sec:indt-recursor, với một động cơ không phụ thuộc vào số.

::: definition def:indt-system-t (Hệ T)
Các kiểu của **Hệ T** là $\mathbb{N}$ và $A \to B$ với các kiểu $A$ và $B$. Các hạng thức của nó là các hạng thức của phép tính λ có kiểu đơn giản theo phong cách Church, với các hằng $0$ và $S$ và một hàm đệ quy nguyên thủy $R_A$ cho mỗi kiểu $A$. Các quy tắc mới là
$$ \frac{}{\Gamma \vdash 0 : \mathbb{N}} \qquad \frac{\Gamma \vdash n : \mathbb{N}}{\Gamma \vdash S\,n : \mathbb{N}} \qquad \frac{\Gamma \vdash a : A \quad \Gamma \vdash g : \mathbb{N} \to A \to A \quad \Gamma \vdash n : \mathbb{N}}{\Gamma \vdash R_A\,a\,g\,n : A} $$
Các hằng $S$ và $R_A$ luôn được viết với đủ mọi đối số của chúng. Bên cạnh bước β có hai bước cho hàm đệ quy nguyên thủy:
$$ R_A\,a\,g\,0 \to a, \qquad R_A\,a\,g\,(S\,n) \to g\,n\,(R_A\,a\,g\,n). $$
Chữ số $\underline{k}$ là $S(S(\cdots(S\,0)))$ với $k$ ký hiệu $S$.
:::

::: lean def:indt-system-t
:::

Hàm đệ quy nguyên thủy là phép đệ quy nguyên thủy tại mọi kiểu. Trên một chữ số nó mở ra một lần cho mỗi $S$, và kết quả là $g$ được áp dụng ngần ấy lần (@fig:indt-system-t). Hàm số liền trước là $\mathit{pred} = \lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,0\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.k)\,n$, còn phép cộng và phép nhân là @exr:indt-add-mul. Một hàm đệ quy nguyên thủy tại kiểu $\mathbb{N} \to \mathbb{N}$ định nghĩa hàm Ackermann, hàm không đệ quy nguyên thủy, vì hàng $m + 1$ là phép lặp của hàng $m$:
$$ \mathit{ack} = \lambda m{:}\mathbb{N}.R_{\mathbb{N} \to \mathbb{N}}\,(\lambda n{:}\mathbb{N}.S\,n)\,(\lambda k{:}\mathbb{N}.\lambda f{:}\mathbb{N} \to \mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,(f\,\underline{1})\,(\lambda j{:}\mathbb{N}.\lambda r{:}\mathbb{N}.f\,r)\,n)\,m. $$

::: figure fig:indt-system-t {fig=f7-indt-system-t width=1.0}
Hàm đệ quy nguyên thủy của Hệ T trên chữ số 3, với các biến tự do $a$ và $g$. Mỗi bước trong ba bước đầu bỏ một $S$ khỏi đối số của $R$ và thêm một $g$, còn bước thứ tư thay $R\,a\,g\,\underline{0}$ bằng $a$, cho ra $g\,\underline{2}\,(g\,\underline{1}\,(g\,\underline{0}\,a))$, như `ExampleNormalize` in ra.
:::

Bộ tính giá trị của `examples/F7/indt` đọc các hạng thức này, kiểm tra kiểu của chúng và rút gọn chúng. Bước tại gốc của nó chính là định nghĩa của phép tính:

```go file=examples/F7/indt/systemt.go region=indt-system-t
// Contract does the step at the root of m, if m is a redex, and names it.
func Contract(m *Term) (*Term, string, bool) {
    switch {
    case m.Kind == TApp && m.M.Kind == TLam: // (λx:A.b) n → b[x := n]
        return subst(m.M.Name, m.N, m.M.M), "β", true
    case m.Kind == TRec && m.K.Kind == TZero: // R a g 0 → a
        return m.M, "ι", true
    case m.Kind == TRec && m.K.Kind == TSucc: // R a g (S n) → g n (R a g n)
        n := m.K.M
        r := &Term{Kind: TRec, M: m.M, N: m.N, K: n}
        return &Term{Kind: TApp, M: &Term{Kind: TApp, M: m.N, N: n}, N: r}, "ι", true
    }
    return nil, "", false
}
```

`Step` co redex tại gốc nếu có, và nếu không thì bước vào bên trong, trong $R_A\,a\,g\,n$ thì trước hết vào $n$. `ExampleNormalize_counts` cho kiểu, giá trị và số bước của mỗi hạng thức:

```text
pred 3   : N = 2     3 β   1 ι
ack 2 2  : N = 7    47 β  31 ι
ack 3 1  : N = 13  176 β 117 ι
```

Trong Lean hàm đệ quy nguyên thủy $R_A$ là `Nat.rec` với động cơ `fun _ => A`, và nhân của Lean tính toán với nó:

```lean
def predT (n : Nat) : Nat := Nat.rec (motive := fun _ => Nat) 0 (fun k _ => k) n
def ackT (m : Nat) : Nat → Nat :=
  Nat.rec (motive := fun _ => Nat → Nat) (fun n => n + 1)
    (fun _ f n => Nat.rec (motive := fun _ => Nat) (f 1) (fun _ r => f r) n) m
example : predT 3 = 2 := rfl
example : ackT 2 2 = 7 := rfl
```

## Tính chuẩn hóa

Tait đưa ra phương pháp của Chương 2 cho chính phép tính này [@tait1967]. Chứng minh cần một sự kiện mới, về hàm đệ quy nguyên thủy, và phần còn lại của chứng minh @thm:stlc-tait giữ nguyên.

::: theorem thm:indt-system-t-sn (Tính chuẩn hóa mạnh của Hệ T) {lean="none: chứng minh bằng tính khả quy cho hàm đệ quy của System T là dài"}
Mọi hạng thức có kiểu của Hệ T đều chuẩn hóa mạnh.
:::

::: proof
Lấy $\mathrm{Red}_{\mathbb{N}} = \mathrm{SN}$ và $\mathrm{Red}_{A \to B}$ như trong @def:stlc-reducible, và gọi một hạng thức là trung tính nếu nó không phải một phép trừu tượng, $0$ hay $S\,n$. Một hạng thức trung tính áp dụng cho một đối số không tạo ra redex mới, vì $R_A$ luôn có đủ ba đối số, nên CR1 tới CR3 đúng với chứng minh của @prop:stlc-reducible-sn.

Một hạng thức $n \in \mathrm{SN}$ chỉ có hữu hạn kết quả rút gọn, theo bổ đề König, vì cây các phép rút gọn của nó phân nhánh hữu hạn và không có đường đi vô hạn. Gọi $\ell(n)$ là số lớn nhất các ký hiệu $S$ ở đầu một kết quả rút gọn của $n$. Nếu $n \to n'$ thì $\ell(n') \le \ell(n)$, và $\ell(m) < \ell(S\,m)$.

Sự kiện mới là $R_A\,a\,g\,n \in \mathrm{Red}_A$ với $a \in \mathrm{Red}_A$, $g \in \mathrm{Red}_{\mathbb{N} \to A \to A}$ và $n \in \mathrm{SN}$. Ta dùng quy nạp trên cặp $(\ell(n), \nu(a) + \nu(g) + \nu(n))$ theo thứ tự từ điển, với $\nu(M)$ là độ dài của phép rút gọn dài nhất của $M$, như trong Chương 2. Hạng thức này trung tính, nên theo CR3 chỉ cần mỗi kết quả rút gọn một bước thuộc $\mathrm{Red}_A$. Một bước bên trong $a$, $g$ hoặc $n$ giữ chúng khả quy theo CR2, không làm tăng $\ell(n)$ và làm giảm tổng. Nếu $n = 0$, bước tại gốc cho $a \in \mathrm{Red}_A$. Nếu $n = S\,m$, nó cho $g\,m\,(R_A\,a\,g\,m)$. Ở đây $m \in \mathrm{SN}$ và $\ell(m) < \ell(n)$, nên $R_A\,a\,g\,m \in \mathrm{Red}_A$ theo giả thiết quy nạp, và khi đó $g\,m\,(R_A\,a\,g\,m) \in \mathrm{Red}_A$ theo định nghĩa của $\mathrm{Red}$ tại các mũi tên. Trường hợp này cần thành phần thứ nhất, vì $\nu(m) = \nu(S\,m)$.

Khi đó chứng minh của @thm:stlc-tait cho $M[\vec{x} := \vec{N}] \in \mathrm{Red}_A$ với $M : A$ có kiểu và $\vec{N}$ khả quy, với các trường hợp mới $0$, $S\,n$ và $R_A\,a\,g\,n$ được cho bởi sự kiện trên và bởi $0, S\,n \in \mathrm{SN}$ với $n \in \mathrm{SN}$. Rồi CR1 với $\vec{N} = \vec{x}$ cho định lý.
:::

Cùng lập luận này xuất hiện ở @exr:stlc-tait1967. Chứng minh dùng quy nạp theo công thức về các tập $\mathrm{Red}_A$, mỗi kiểu một tập, và không một phép quy nạp nào của số học bậc nhất bao được mọi kiểu. Các hàm mà Hệ T định nghĩa được khớp với cái giá này.

::: theorem thm:indt-system-t-pa (Gödel) {lean="none: phát biểu cần số học Peano và tính toàn phần chứng minh được, mà Lean không định nghĩa"}
Một hàm $f : \mathbb{N}^k \to \mathbb{N}$ được định nghĩa bởi một hạng thức đóng của Hệ T có kiểu $\mathbb{N} \to \cdots \to \mathbb{N} \to \mathbb{N}$ khi và chỉ khi nó toàn phần chứng minh được trong số học Peano. Tức là có một công thức $\Sigma_1$ $\varphi(\vec{x}, y)$ định nghĩa đồ thị của nó, sao cho số học Peano chứng minh được $\forall \vec{x}\,\exists y\,\varphi(\vec{x}, y)$.
:::

Định lý được phát biểu không kèm chứng minh [@godel1958; @girard1989]. Một chiều là phép diễn giải Dialectica của Gödel, biến một chứng minh của $\forall \vec{x}\,\exists y\,\varphi$ thành một hạng thức tính ra $y$. Chiều kia hình thức hóa tính chuẩn hóa của từng hạng thức riêng rẽ. Hàm tính giá trị của mỗi hạng thức đóng kiểu $\mathbb{N} \to \mathbb{N}$ tại chính chỉ số của nó là toàn phần nhưng không được định nghĩa bởi một hạng thức nào, theo lập luận đường chéo của @sec:stlc-expressive. Vậy số học Peano không chứng minh được nó toàn phần. Chương 6 đã thấy cùng mô hình này cho Hệ F và số học bậc hai.
