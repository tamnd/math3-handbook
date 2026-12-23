---
title: Tính bất toàn từ bài toán dừng
source: content/F5-computability/09-incompleteness-theorems/04-ginc-halting.md
source_hash: "ea3fb40d"
translator: agent
reviewed_by: ""
---

Mỗi $e \in K$ cho một câu $\Sigma_1$ đúng $\kappa(\bar{e})$, mà $\mathsf{Q}$ chứng minh được. Nếu một lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ có tập tiên đề c.e. còn chứng minh được $\neg \kappa(\bar{e})$ với mọi $e \notin K$, thì một cuộc tìm kiếm qua các định lý của nó sẽ quyết định được $K$. @fig:ginc-halting-to-theory vẽ lập luận này. Nó cho ngay tính bất toàn, nhưng chỉ với các lý thuyết có các định lý đều đúng. Chứng minh của Kleene dưới đây chỉ cần tính phi mâu thuẫn, và nó dùng các tập không tách được của Chương 8.

::: figure fig:ginc-halting-to-theory {fig=f5-ginc-halting-to-theory width=1.0}
Các câu $\kappa(\bar{e})$ với $e \in K$ là định lý của $\mathsf{Q}$. Một lý thuyết phi mâu thuẫn $T$ còn chứng minh được $\neg \kappa(\bar{e})$ với mọi $e \notin K$ thì sẽ quyết định được $K$: liệt kê các định lý và chờ $\kappa(\bar{e})$ hoặc $\neg \kappa(\bar{e})$. Vậy $T$ để lại một câu $\neg \kappa(\bar{e})$ nào đó không chứng minh được.
:::

## Cuộc đua giữa các nhân chứng

Câu $\kappa(\bar{e})$ chứng minh được khi nó đúng, nhưng $\mathsf{Q}$ không nhất thiết bác bỏ nó khi nó sai. Mẹo Rosser sửa chỗ này cho hai tập c.e. rời nhau: so sánh nhân chứng cho tập này với các nhân chứng cho tập kia, và để nhân chứng nhỏ hơn thắng.

::: proposition prop:ginc-rosser (Phép so sánh của Rosser) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Cho $A, B \subseteq \mathbb{N}$ là hai tập c.e. rời nhau. Có một công thức $\alpha(x)$ sao cho $\mathsf{Q} \vdash \alpha(\bar{e})$ với mọi $e \in A$ và $\mathsf{Q} \vdash \neg \alpha(\bar{e})$ với mọi $e \in B$.
:::

::: proof
Theo @thm:ginc-ce-sigma-one, và bằng cách chặn khối lượng từ như trong chứng minh của @thm:ginc-representability, $A$ và $B$ được định nghĩa bởi $\exists w \, \theta_A(x, w)$ và $\exists w \, \theta_B(x, w)$ với $\theta_A$ và $\theta_B$ bị chặn. Cho
$$ \alpha(x) = \exists w \, \bigl( \theta_A(x, w) \wedge \forall z \, (z \preceq w \to \neg \theta_B(x, z)) \bigr) . $$
Cho $e \in A$ với nhân chứng $n$. Vì $e \notin B$, mỗi $\theta_B(\bar{e}, \bar{j})$ đều sai, và $\mathsf{Q}$ bác bỏ nó. Cùng với @lem:ginc-order, điều này cho $\mathsf{Q} \vdash \alpha(\bar{e})$, với nhân chứng $\bar{n}$. Cho $e \in B$ với nhân chứng $n$, và giả sử $\alpha(\bar{e})$ đúng trong một mô hình của $\mathsf{Q}$ với nhân chứng $a$. Nếu $\bar{n} \preceq a$ thì $\neg \theta_B(\bar{e}, \bar{n})$, nhưng $\mathsf{Q}$ chứng minh $\theta_B(\bar{e}, \bar{n})$. Nếu $a \preceq \bar{n}$ thì $a = \bar{j}$ theo @lem:ginc-order, và $\theta_A(\bar{e}, \bar{j})$ sai vì $e \notin A$. Vậy $\mathsf{Q} \vdash \neg \alpha(\bar{e})$.
:::

## Định lý Kleene

::: theorem thm:ginc-undecidable (Kleene) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Không có tập quyết định được nào gồm các câu của $\mathcal{L}_A$ chứa mọi định lý của $\mathsf{Q}$ mà không chứa câu nào bị $\mathsf{Q}$ bác bỏ. Do đó:

1. không chương trình nào quyết định được các định lý của một lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ trong $\mathcal{L}_A$;
2. mọi lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ có tập tiên đề c.e. đều không đầy đủ.
:::

::: proof
Cho $A = \{ e : \varphi_e(e) = 0 \}$ và $B = \{ e : \varphi_e(e) = 1 \}$, hai tập này là c.e., rời nhau và không tách được bằng tập quyết định được (@thm:cenum-inseparable). Lấy $\alpha$ từ @prop:ginc-rosser. Giả sử một tập quyết định được $C$ gồm các câu chứa các định lý của $\mathsf{Q}$ mà không chứa câu nào bị $\mathsf{Q}$ bác bỏ. Khi đó $\{ e : \alpha(\bar{e}) \in C \}$ quyết định được. Nó chứa $A$, và rời với $B$, vì $\mathsf{Q}$ bác bỏ $\alpha(\bar{e})$ với $e \in B$. Điều này mâu thuẫn với tính không tách được.

Với phần 1, các định lý của $T$ tạo thành một tập $C$ như vậy: nếu $\mathsf{Q} \vdash \neg \sigma$ và $T \vdash \sigma$ thì $T$ mâu thuẫn. Với phần 2, một lý thuyết đầy đủ có tập tiên đề c.e. là quyết định được (@prop:cenum-complete-decidable), và phần 1 không cho phép điều đó.
:::

Phần 2 là định lý bất toàn thứ nhất ở dạng của Rosser (@cor:inc-rosser): tính phi mâu thuẫn là đủ, không cần tính $\omega$-phi mâu thuẫn như trong @thm:inc-first. Phần 1 là phần 1 của @cor:inc-church.

Chứng minh cho thấy các câu không quyết định được tồn tại, và một cuộc đua biến điều đó thành một câu cụ thể. Cho $T$ như trong phần 2, và viết $\sigma_e$ thay cho $\alpha(\bar{e})$.

::: algorithm alg:ginc-rosser (Cuộc đua của Rosser)
Đầu vào: một số $e$. Đầu ra: $1$ hoặc $0$, hoặc không có đầu ra.

1. Với $s = 0, 1, 2, \dots$: liệt kê các định lý của $T$ trong $s$ giai đoạn (@thm:cenum-theories).
2. Nếu $\sigma_e$ được liệt kê, xuất $1$. Nếu $\neg \sigma_e$ được liệt kê, xuất $0$. Nếu cả hai xuất hiện tại giai đoạn $s$, xuất $1$.
:::

Cho $g$ là hàm bộ phận của @alg:ginc-rosser, và $r$ là một chỉ số của nó. Nếu $T \vdash \sigma_r$ thì cuộc đua xuất $1$, vì $T$ không bao giờ chứng minh $\neg \sigma_r$. Khi đó $\varphi_r(r) = 1$, nên $r \in B$, và $\mathsf{Q} \vdash \neg \sigma_r$, điều này không thể xảy ra. Nếu $T \vdash \neg \sigma_r$ thì $\varphi_r(r) = 0$, nên $r \in A$, và $\mathsf{Q} \vdash \sigma_r$. Vậy $T$ không quyết định câu nào trong hai câu đó, và $\sigma_r$ sai trong $\mathfrak{N}$, vì $r \notin A$. @fig:ginc-rosser chạy cuộc đua trên một lý thuyết đồ chơi.

::: figure fig:ginc-rosser {fig=f5-ginc-rosser width=1.0}
Cuộc đua của @alg:ginc-rosser trên một lý thuyết đồ chơi, trong đó các chứng minh của “$\varphi_e(e) = 0$” là các lần chạy dừng với đầu ra $0$, còn các phép bác bỏ là các lần chạy dừng với một đầu ra khác. Với $e = 0$, một chứng minh thắng tại giai đoạn $0$; với $e = 2$, một phép bác bỏ thắng tại giai đoạn $1$; với $e = 22$, có chương trình không bao giờ dừng, không có gì tới trong $50$ giai đoạn.
:::

Hàm `Race` của `examples/F5/arith` là vòng lặp của thuật toán. Các phép kiểm tra chứng minh được truyền vào dưới dạng hàm.

```go file=examples/F5/arith/search.go region=race
for s := 0; s < limit; s++ {
    if proof(s) {
        return 1, s
    }
    if refute(s) {
        return 0, s
    }
}
return -1, limit
```

## Các chân lý của số học

::: proposition prop:ginc-th-n-not-ce (Chân lý không là c.e.) {lean="none: chứng minh cần định lý biểu diễn, mà thư viện này chưa phát biểu"}
Lý thuyết $\operatorname{Th}(\mathfrak{N})$ không là c.e. Mọi lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ có tập tiên đề c.e. đều để lại một câu đúng $\neg \kappa(\bar{e})$ nào đó không chứng minh được, tức phủ định của một câu $\Sigma_1$.
:::

::: proof
$\operatorname{Th}(\mathfrak{N})$ đầy đủ, phi mâu thuẫn và chứa $\mathsf{Q}$. Nếu nó là c.e. thì nó sẽ quyết định được theo @prop:cenum-complete-decidable, trái với phần 1 của @thm:ginc-undecidable. Với khẳng định thứ hai, $T$ chứng minh $\kappa(\bar{e})$ với $e \in K$ theo @thm:ginc-sigma-one-complete, nên khi đó nó không chứng minh $\neg \kappa(\bar{e})$. Do đó $\{ e : T \vdash \neg \kappa(\bar{e}) \}$ là một tập con c.e. của $\overline{K}$, mà $\overline{K}$ không là c.e. (@prop:cenum-k-ce).
:::

Vậy chân lý không là c.e. Định lý Tarski (@thm:inc-tarski) nói nhiều hơn, rằng chân lý thậm chí không định nghĩa được. Mệnh đề này cũng trả lời @exr:inc-th-not-listable của F2.

::: check chk:ginc-halting
1. Phần 2 của @thm:ginc-undecidable bỏ đi giả thiết nào của @thm:inc-first?
2. Trong @alg:ginc-rosser, cả $\sigma_e$ và $\neg \sigma_e$ có thể cùng xuất hiện không?
3. $\neg \kappa(\bar{e})$ có đúng khi $e = 22$ không?
:::
