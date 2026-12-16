---
title: Lời giải
source: content/F4-formal-mathematics/10-large-projects/solutions.md
source_hash: "28c167ba"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:blue-history
1. Ông kiểm tra cuốn *Grundlagen der Analysis* của Landau, cuốn sách dựng các hệ số từ số tự nhiên tới số phức. Ông làm xong năm 1977, trong luận án của mình.
2. HOL Light kiểm tra phần lớn chứng minh. Danh sách các đồ thị phẳng đến từ một chương trình, và Nipkow cùng những người khác đã kiểm tra trong Isabelle rằng danh sách đó đầy đủ.
3. Thứ nhất: một chứng minh lớn cần một thư viện lớn, và thư viện thường có giá trị hơn định lý. Thứ hai: một chứng minh lớn cần nhiều người, và do đó cần một kế hoạch để họ chia sẻ công việc.
:::

::: answer chk:blue-blueprint
1. Các nút `def:gcd` và `def:prime`.
2. Một chu trình sẽ làm cho một nút nào đó phụ thuộc, qua các nút khác, vào chính nó. Khi đó không thứ tự nào liệt kê mỗi nút sau các nút mà nó dùng, và chứng minh của nút đó sẽ là vòng quanh.
3. Có. Lấy một nút mà chứng minh của nó dùng một bổ đề đã được phát biểu trong Lean nhưng chưa được chứng minh. Với `leanblueprint`, chứng minh của nút đó sẵn sàng, vì nó có thể dùng bổ đề qua `sorry` của bổ đề. Trong chương này, nút đó chưa sẵn sàng cho tới khi bổ đề được chứng minh.
:::

::: answer chk:blue-lte
1. Chứng minh dài và tinh tế, ít người đã đọc trọn nó, và ông có những nghi ngờ nhỏ về nó. Một chứng minh hình thức sẽ kiểm tra từng bước, cả những bước mà chưa ai khác đọc.
2. Nó chứa phần khó nhất của chứng minh, và nó có thể được phát biểu và chứng minh mà không cần phần còn lại của toán học cô đặc. Khi nó xong, các nghi ngờ về lập luận chính không còn nữa.
3. Một phần của công việc có một phát biểu hình thức chính xác. Người ta có thể chứng minh nó mà không cần biết nó được dùng thế nào, và những người khác có thể dùng nó trước khi nó được chứng minh.
:::

::: answer chk:blue-pfr
1. Nếu $A$ là một không gian con thì $A + A = A$, nên $K = 1$ thỏa mãn, và $A$ được phủ bởi một bản tịnh tiến của chính nó. Giả thuyết nói rằng các tập gần với trường hợp này thì gần với một không gian con.
2. Khoảng cách Ruzsa chỉ cần các phát biểu của các luật của entropy. Trong Lean, một bổ đề có thể được dùng trong khi chứng minh của nó vẫn là `sorry`, nên công việc về khoảng cách Ruzsa có thể bắt đầu ngay khi các phát biểu này có trong Lean.
3. Đường đi dài nhất có 17 nút. Mỗi nút trên nó chỉ có thể bắt đầu sau khi nút đứng trước nó xong, nên đường đi này mất 17 ngày, với bất kỳ số người làm nào.
:::

::: answer chk:blue-flt
1. Nếu $a^n + b^n = c^n$ và $p$ chia hết $n$ thì $(a^{n/p})^p + (b^{n/p})^p = (c^{n/p})^p$. Mỗi $n \ge 3$ có một ước nguyên tố $p \ge 3$ hoặc chia hết cho 4. Các trường hợp $n = 4$ và $n = 3$ là các định lý cũ của Fermat và Euler, nên chỉ còn lại các số nguyên tố $p \ge 5$.
2. Nó có nghĩa là dự án chứng minh định lý trong Lean từ một danh sách các phát biểu đã được công bố trước cuối năm 1989, và phát biểu các phát biểu này trong Lean mà không có chứng minh. Định lý của Mazur năm 1977, một nút xám của hình, là một phát biểu như vậy.
3. Để đưa các đối tượng chính của lý thuyết số hiện đại vào Mathlib, ở một dạng mà người khác có thể dùng. Hoặc: để có một tài liệu trong đó người ta có thể theo dõi chứng minh hiện đại từng nút một.
:::

::: answer chk:blue-contribute
1. Bản thiết kế cho biết những nút nào sẵn sàng, những nút nào chưa ai làm, và chứng minh trên giấy là gì. Không có chứng minh trên giấy thì mã Lean của một nút khó viết.
2. Chạy `#print axioms` trên nút của bạn. Nếu `sorryAx` có trong danh sách, hãy tìm `sorry`: trong chứng minh của bạn, hoặc trong một nút mà chứng minh của bạn dùng. Nếu nó nằm trong một nút mà bạn dùng thì nút của bạn vẫn ổn, nhưng cảnh báo đến từ nút kia.
3. Một pull request nhỏ được duyệt nhanh, và một lỗi trong nó dễ tìm. Một pull request lớn phải chờ lâu hơn, và nó có thể xung đột với công việc của người khác trong khi chờ.
:::

## Lời giải

::: solution exr:blue-read-frontier
Các nút sẵn sàng là `prop:divides-rules`, `thm:division-algorithm`, `def:coprime` và `def:prime`: mọi nút mà chúng dùng đều đã được chứng minh. Các nút khác phải chờ. Nút `thm:bezout` chờ `prop:divides-rules` và `thm:division-algorithm`. Nút `lem:div-coprime-divides` chờ `thm:bezout` và `def:coprime`. Bổ đề Euclid chờ `lem:div-coprime-divides` và `def:prime`, và `cor:pc-euclid-many` chờ bổ đề Euclid. Nút `prop:ind-prime-product` chờ `def:prime`, và định lý cơ bản chờ `cor:pc-euclid-many` và `prop:ind-prime-product`.
:::

::: solution exr:blue-draw-short
Một bản thiết kế với năm nút: `def:divides`; `prop:divides-rules`, nút dùng `def:divides`; `def:prime`, nút dùng `def:divides`; `ex:ind-prime-divisor`, mỗi $N \ge 2$ có một ước nguyên tố, nút dùng `def:prime`; và `thm:infinitely-many-primes`, nút dùng `prop:divides-rules`, `def:prime` và `ex:ind-prime-divisor`. Chứng minh của định lý cần quy tắc rằng $q \mid N$ và $q \mid M$ cho $q \mid N - M$, và sự kiện rằng không số nguyên tố nào chia hết 1. Cả hai đều đến từ các quy tắc và định nghĩa của số nguyên tố. Một thứ tự tô pô là thứ tự của danh sách trên. Đồ thị có sáu cung: từ `def:divides` tới `prop:divides-rules` và tới `def:prime`, từ `def:prime` tới `ex:ind-prime-divisor` và tới định lý, và từ `prop:divides-rules` và `ex:ind-prime-divisor` tới định lý.
:::

::: solution exr:blue-colours
Theo các trạng thái của chương này, nút ở trạng thái đã phát biểu: nó chưa sẵn sàng, vì một trong các nút mà nó dùng chưa được chứng minh, nhưng phát biểu của nó đã có trong Lean. Theo quy tắc của `leanblueprint`, chứng minh có thể bắt đầu: cả hai nút mà nó dùng đều đã được phát biểu, và như thế là đủ.
:::

::: solution exr:blue-history-order
Lần kiểm tra cuốn *Grundlagen* trong Automath (1977). Định lý bốn màu trong Coq (2005). Định lý cấp lẻ trong Coq (2012). Sự hoàn thành Flyspeck trong HOL Light và Isabelle (2014). Sự hoàn thành Liquid Tensor Experiment trong Lean 3 (2022). Giả thuyết PFR trong Lean 4 (2023).
:::

::: solution exr:blue-write-chapter
Tiêu chuẩn hạt nhân chỉ dùng các định nghĩa, định lý về hạng và số khuyết dùng lý thuyết số chiều, và hệ quả dùng cả hai.

```latex
\begin{theorem}[Rank-nullity]\label{thm:fla-rank-nullity}
  \lean{LinearMap.finrank_range_add_finrank_ker} \leanok
  \uses{def:fla-kernel, def:fla-image}
  If $V$ has finite dimension, then $\dim \operatorname{im} T + \dim \ker T = \dim V$.
\end{theorem}
\begin{proof}
  \leanok \uses{thm:fla-kernel-image-subspaces}
  Extend a basis of the kernel to a basis of $V$.
\end{proof}

\begin{theorem}\label{thm:fla-kernel-injective}
  \lean{LinearMap.ker_eq_bot} \leanok \uses{def:fla-kernel}
  $T$ is injective exactly when $\ker T = \{0\}$.
\end{theorem}
\begin{proof}
  \leanok
  If $T u = T v$, then $u - v$ is in the kernel.
\end{proof}

\begin{corollary}\label{cor:fla-injective-iff-surjective}
  \lean{LinearMap.injective_iff_surjective} \leanok
  An operator of a space of finite dimension is injective exactly when it is surjective.
\end{corollary}
\begin{proof}
  \leanok \uses{thm:fla-rank-nullity, thm:fla-kernel-injective}
  $T$ is injective iff $\dim \ker T = 0$ iff $\dim \operatorname{im} T = \dim V$.
\end{proof}
```

Chứng minh định lý về hạng và số khuyết ở Mục 9.6 cũng dùng sự tồn tại của phần bù. Trong một bản thiết kế đầy đủ, đó sẽ là một nút nữa, hoặc một nút `\mathlibok` trỏ tới Mathlib.
:::

::: solution exr:blue-orders
Nút $a$ đứng trước $b$ và $c$, và cả hai đứng trước $d$. Vậy khi không có $e$ thì có hai thứ tự, $a, b, c, d$ và $a, c, b, d$. Nút $e$ có thể đặt vào bất kỳ vị trí nào trong năm vị trí của một thứ tự như vậy, nên có $2 \cdot 5 = 10$ thứ tự. Hai trong số chúng bắt đầu bằng $e$: $e, a, b, c, d$ và $e, a, c, b, d$.
:::

::: solution exr:blue-workers-bound
Mỗi ngày, những người làm chứng minh được nhiều nhất $k$ nút, nên sau $t$ ngày có nhiều nhất $kt$ nút đã được chứng minh. Cả $n$ nút chỉ được chứng minh hết khi $kt \ge n$, tức là $t \ge \lceil n/k \rceil$. Gọi $v_1, \dots, v_L$ là các nút của một đường đi dài nhất, với một cung từ $v_i$ tới $v_{i+1}$. Nút $v_{i+1}$ chỉ có thể bắt đầu vào một ngày sau khi $v_i$ được chứng minh, nên $v_i$ được chứng minh vào ngày $i$ hoặc muộn hơn, và $v_L$ vào ngày $L$ hoặc muộn hơn. Với đồ thị PFR, cận là $\max(17, 47) = 47$ với hai người làm, $\max(17, 24) = 24$ với bốn người, và $\max(17, 12) = 17$ với tám người. Chương trình cần 47, 24 và 17 ngày, nên các kế hoạch của nó là tốt nhất.
:::

::: solution exr:blue-eight-days
Đường đi dài nhất là `thm:well-ordering`, `thm:division-algorithm`, `thm:bezout`, `lem:div-coprime-divides`, `thm:euclid-lemma`, `cor:pc-euclid-many` và định lý cơ bản. Trong một kế hoạch bảy ngày, nút thứ $i$ của đường đi này phải được chứng minh đúng vào ngày $i$. Vậy `thm:bezout` được chứng minh vào ngày 3, và mọi nút mà nó dùng được chứng minh trước hết ngày 2: `prop:divides-rules`, `thm:division-algorithm`, `thm:well-ordering`, và cùng với `def:gcd` còn có `def:divides`. Các nút `prop:divides-rules` và `def:gcd` dùng `def:divides`, nên `def:divides` được chứng minh vào ngày 1 và cả hai nút kia vào ngày 2. Nút `thm:division-algorithm` cũng được chứng minh vào ngày 2. Như vậy có ba nút vào ngày 2 cho hai người làm, điều này không thể. Vậy hai người làm cần ít nhất tám ngày.
:::

::: solution exr:blue-leanblueprint-ready
Cả 13 chứng minh có thể bắt đầu cùng lúc: mỗi nút đều đã được phát biểu, nên mỗi nút mà một chứng minh dùng đều đã được phát biểu. Hai người làm cần $\lceil 13/2 \rceil = 7$ ngày, và 13 người làm cần một ngày. Điều này không mâu thuẫn với @exr:blue-workers-bound, vì cận đó giả sử rằng một chứng minh chỉ có thể bắt đầu khi các nút mà nó dùng đã được chứng minh. Với `sorry` trong Lean, một chứng minh có thể dùng một bổ đề chưa có chứng minh, nên các chuỗi không còn áp một thứ tự lên công việc. Ngày của chứng minh cuối cùng là ngày đầu tiên mà cả định lý có một chứng minh không có `sorry`.
:::

::: solution exr:blue-frontier-run
Lần chạy `go test -v` vượt qua các bài kiểm thử `TestFTA`, `TestPFR`, `TestFrontierAllAtOnce`, `TestCycle` và `TestParseErrors`. Bài kiểm thử dưới đây chứng minh mọi nút sẵn sàng trong mỗi vòng và kiểm tra kích thước của các tuyến đầu.

```go file=examples/F4/blueprint/blueprint_test.go region=rounds
func TestFrontierAllAtOnce(t *testing.T) {
    g := load(t, "pfr.txt")
    done := map[string]bool{}
    var sizes []int
    for len(done) < len(g.Nodes) {
        front := Ready(g, done)
        sizes = append(sizes, len(front))
        for _, v := range front {
            done[v] = true
        }
    }
    want := []int{13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1, 2}
    if len(sizes) != len(want) {
        t.Fatalf("sizes %v", sizes)
    }
    for i := range want {
        if sizes[i] != want[i] {
            t.Fatalf("sizes %v, want %v", sizes, want)
        }
    }
}
```

Có 17 vòng, với các tuyến đầu gồm 13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1 và 2 nút. Ở vòng $i$, bài kiểm thử chứng minh các nút mà đường đi dài nhất kết thúc tại chúng có $i$ nút, như một phép quy nạp theo $i$ cho thấy. Vậy số vòng là số nút trên một đường đi dài nhất, 17.
:::

::: solution exr:blue-ready-lean
Mã Lean của các lời giải tạo thành một tệp. Một nút sẵn sàng khi nó chưa xong và mỗi nút mà nó dùng đã xong. Khẳng định thứ nhất suy ra từ định nghĩa. Với khẳng định thứ hai, quan hệ `uses` không có chu trình trên một kiểu hữu hạn, nên nó là một quan hệ bị chặn dưới tốt, và một nút chưa xong và cực tiểu theo `uses` thì sẵn sàng.

```lean
namespace F4.Sol

def Ready {α : Type} (uses : α → α → Prop) (done : Set α) (b : α) : Prop :=
  b ∉ done ∧ ∀ a, uses a b → a ∈ done

theorem ready_independent {α : Type} (uses : α → α → Prop) (done : Set α) (a b : α)
    (ha : Ready uses done a) (hb : Ready uses done b) : ¬ uses a b :=
  fun hab => ha.1 (hb.2 a hab)

theorem exists_ready {α : Type} [Finite α] (uses : α → α → Prop)
    (acyclic : ∀ a, ¬ Relation.TransGen uses a a) (done : Set α) (h : ∃ b, b ∉ done) :
    ∃ b, Ready uses done b := by
  have : Std.Irrefl (Relation.TransGen uses) := ⟨acyclic⟩
  have wf : WellFounded uses :=
    (Finite.wellFounded_of_trans_of_irrefl (Relation.TransGen uses)).mono
      (fun _ _ hab => Relation.TransGen.single hab)
  obtain ⟨b, hb, hmin⟩ := wf.has_min doneᶜ h
  refine ⟨b, hb, fun a hab => ?_⟩
  by_contra ha
  exact hmin a ha hab
```

Quan hệ `Relation.TransGen uses` có tính bắc cầu, và `acyclic` nói rằng nó không phản xạ. Trên một kiểu hữu hạn, một quan hệ như vậy là bị chặn dưới tốt theo `Finite.wellFounded_of_trans_of_irrefl`, và `WellFounded.mono` chuyển điều này sang `uses`, quan hệ được chứa trong nó. Khi đó `WellFounded.has_min` cho một nút `b` nằm ngoài `done` sao cho không nút nào nằm ngoài `done` dùng nó. Đây là bước đi của chứng minh trên giấy, ở một dạng mà Mathlib đã làm sẵn.
:::

::: solution exr:blue-two-nodes
Định nghĩa của `IsCoprime a b` là `∃ u v, u * a + v * b = 1`. Nhân với `c`: khi đó `c = a * (u * c) + v * (b * c)`, và `a` chia hết cả hai số hạng.

```lean
theorem coprime_dvd (a b c : ℤ) (hab : IsCoprime a b) (h : a ∣ b * c) : a ∣ c := by
  obtain ⟨u, v, huv⟩ := hab
  have hc : c = a * (u * c) + v * (b * c) := by linear_combination (-c) * huv
  rw [hc]
  exact dvd_add (dvd_mul_right a _) (dvd_mul_of_dvd_right h v)

theorem euclid_lemma (p a b : ℤ) (hp : Irreducible p) (h : p ∣ a * b) :
    p ∣ a ∨ p ∣ b := by
  by_cases ha : p ∣ a
  · exact Or.inl ha
  · exact Or.inr (coprime_dvd p a b ((Irreducible.coprime_iff_not_dvd hp).2 ha) h)

end F4.Sol
```

Bổ đề `Irreducible.coprime_iff_not_dvd` nói rằng một `p` bất khả quy nguyên tố cùng nhau với `a` đúng khi nó không chia hết `a`. Hai định lý này là hai nút của bản thiết kế, và định lý thứ hai dùng định lý thứ nhất, như cung của nó trong @fig:blue-frontier cho thấy.
:::

::: solution exr:blue-kepler
Chứng minh năm 1998 có ba loại tính toán: một số lớn các quy hoạch tuyến tính, việc kiểm tra nhiều bất đẳng thức phi tuyến bằng số học khoảng, và danh sách các đồ thị phẳng thuần (tame). Flyspeck kiểm tra các bất đẳng thức và các quy hoạch tuyến tính trong HOL Light. Với các quy hoạch tuyến tính, một bộ giải bên ngoài tìm ra các đáp án, và HOL Light kiểm tra các chứng chỉ ngắn của chúng. Nipkow và các đồng tác giả kiểm tra danh sách đồ thị trong Isabelle, và hai phần gặp nhau tại một phát biểu về danh sách này. Vậy kết quả dựa trên hai hệ thống, vì công việc về các đồ thị đã được làm trong Isabelle. Hãy so sánh cách đọc của bạn với phần mở đầu của bài báo [@hales2017].
:::

::: solution exr:blue-lte-lessons
Một ranh giới trừu tượng là một định nghĩa hoặc một phát biểu trong Lean chia công việc ra. Ở một phía, người ta chứng minh nó; ở phía kia, người ta dùng nó; và không phía nào cần các chi tiết của phía kia. Trong cách phát triển dựa trên đặc tả, nhóm viết phát biểu hình thức trước, làm đặc tả, và viết chứng minh sau. Trong Chương 9, số chiều `Module.finrank` của Mathlib là một ranh giới trừu tượng: chứng minh định lý về hạng và số khuyết dùng các luật của nó, không dùng định nghĩa của nó. Các phát biểu hình thức của Mục 9.1, được kiểm tra với `sorry` trước khi có chứng minh, là một trường hợp nhỏ của một đặc tả đến trước. Hãy so sánh câu trả lời của bạn với bài báo [@commelin2024].
:::
