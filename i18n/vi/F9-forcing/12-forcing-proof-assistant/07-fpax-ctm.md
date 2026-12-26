---
title: "Con đường kia"
source: content/F9-forcing/12-forcing-proof-assistant/07-fpax-ctm.md
source_hash: "e131221e"
translator: agent
reviewed_by: ""
---

Định lý Cohen dùng bao nhiêu tiên đề thay thế? Trong Mục 5.8, ta đã nói “một danh sách hữu hạn” mà không đếm. Người làm việc với một trợ lý chứng minh phải viết danh sách đó ra. Câu trả lời của Gunther, Pagano, Sánchez Terraf và Steinberg [@gunther2024] là: 21 cho một mô hình không có CH, và 22 nếu ta cũng muốn có mô hình với CH.

## Isabelle/ZF

Chương trình của họ là Isabelle/ZF. Logic của chương trình này là logic bậc nhất với các tiên đề của ZF. Vậy các đối tượng của nó là các tập ngay từ đầu, và một mô hình bắc cầu đếm được $M$ là một tập như mọi tập khác.

Nhiều thứ đã có sẵn từ trước. Paulson [@paulson2003] đã xây dựng lớp $\mathbf{L}$ trong Isabelle/ZF. Ông chứng minh rằng $\mathbf{L}$ thỏa mãn $\mathbf{V} = \mathbf{L}$, và rằng $\mathbf{V} = \mathbf{L}$ kéo theo tiên đề chọn. Với phần thứ nhất, ông cần tính tuyệt đối cho một danh sách dài các khái niệm, như trong Chương 1 và Chương 2. Ông nói rằng chương trình không thể nối hai phần lại: trong phần thứ nhất, mọi lượng từ chạy trên $\mathbf{L}$, còn trong phần thứ hai, chúng chạy trên $\mathbf{V}$. Trên giấy, ta đi từ phần này sang phần kia bằng một nhận xét về các chứng minh. Để làm việc đó, chương trình cần các công thức và các chứng minh như các đối tượng, như trong Mục 12.3.

Bốn tác giả đi theo con đường của Chương 4 đến Chương 6, tức là con đường phía dưới trong @fig:fpax-two-roads. Họ định nghĩa các tên, giá trị của chúng và quan hệ $\Vdash^*$, rồi chứng minh định lý forcing. Kết quả như sau. Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Khi đó có một mô hình bắc cầu đếm được $N \supseteq M$ của ZFC và $\neg$CH với cùng các số thứ tự, và cũng có một mô hình như vậy của ZFC và CH. Chứng minh không dùng tiên đề chọn ở ngoài $M$.

::: figure fig:fpax-two-roads {fig=f9-fpax-two-roads width=0.95}
Hai con đường từ một poset đến một định lý. Con đường phía trên là con đường của Mục 12.6. Mũi tên cuối cùng của con đường phía dưới là nét đứt: nó cần một lập luận về các chứng minh trong ZFC, và dự án trong Isabelle không chứa lập luận đó.
:::

Mũi tên nét đứt là Mục 5.8: một chứng minh của CH dùng hữu hạn tiên đề, và với các tiên đề này có một mô hình bắc cầu đếm được. Lập luận này nói về các phép suy dẫn, và các tác giả cho biết họ không hình thức hóa nó. Con đường phía trên kết thúc bằng một câu về các phép suy dẫn trong ZFC. Nhưng con đường đó dùng các vũ trụ của Lean, còn con đường phía dưới ở lại trong một lý thuyết như ZF.

## Danh sách

Các tác giả bắt đầu từ các tiên đề của Zermelo cùng với tiên đề chọn, tức là có tiên đề tách và không có tiên đề thay thế. Sau đó họ thêm các thể hiện của tiên đề thay thế mà chương trình đòi hỏi.

| dùng cho việc gì | số thể hiện |
|---|---|
| bao đóng bắc cầu, hạng, các tầng $V_\alpha$ | 4 |
| kiểu thứ tự và hàm $\alpha \mapsto \aleph_\alpha$ | 4 |
| tám thể hiện đó, cho mở rộng $M[G]$ | 8 |
| các tên chính tắc, forcing cho công thức nguyên tử, tên của $G$ | 3 |
| một phép đệ quy với một hàm chọn, cho bổ đề hệ Δ | 2 |
| tổng cộng, cho $\neg$CH | 21 |
| chọn phụ thuộc, cho CH | 1 |

Dòng thứ ba là định lý của Mục 5.6 khi nhìn gần. Với một thể hiện $\varphi$ trong $M[G]$, ta dùng một thể hiện $\psi$ trong $M$, và $\psi$ nói về việc cưỡng bức $\varphi$. Riêng định lý forcing chỉ cần 7 thể hiện, là các thể hiện ở dòng thứ nhất và dòng thứ tư. Một thứ tự khác của các bổ đề có thể cho một danh sách khác, và các tác giả cho biết một số thể hiện đến từ thư viện cũ hơn.

Trong bài báo, họ cũng cho biết thời gian đã dùng vào việc gì. Phần toán học của $\neg$CH hoàn thành vào cuối tháng 11 năm 2020, và dòng cuối cùng được viết xong chín tháng sau đó. Khoảng thời gian này dành cho những sự kiện như “phép xây dựng này thuộc $M$” và “công thức này có ba biến tự do”.

::: example ex:fpax-three-languages (Một bổ đề trong ba ngôn ngữ)
Đây là @lem:cnch-delta-system bằng lời. Mỗi họ không đếm được $F$ gồm các tập hữu hạn có một họ con không đếm được $D$ và một tập $R$ sao cho $A \cap B = R$ với mọi $A, B \in D$ khác nhau. Trong Isabelle/ZF, bổ đề này là đoạn văn bản sau, lấy từ mục trong kho lưu trữ [@terraf2020].

```text
lemma delta_system_uncountable:
  assumes "∀A∈F. Finite(A)" "uncountable(F)"
  shows "∃D. D ⊆ F ∧ delta_system(D) ∧ D ≈ ℵ⇘1⇙"
```

Trong Lean 4, bổ đề là dòng đầu của một định lý mà Mục 12.8 chứng minh.

```lean
theorem delta_system {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R
```

Ba phát biểu gần như nói cùng một điều. Trong Isabelle, $F$ là một tập các tập, và “hữu hạn” là một giả thiết. Trong Lean, các thành viên của họ là hữu hạn do kiểu của chúng, và mọi phần tử của các thành viên đều đến từ một kiểu `α`. Tập $D$ của Isabelle có đúng $\aleph_1$ phần tử, còn trong Lean, tập này là không đếm được. Mỗi tập không đếm được có một tập con với $\aleph_1$ phần tử, nên các phát biểu tương đương.
:::

::: check chk:fpax-ctm
1. Định lý forcing không cần các thể hiện cho kiểu thứ tự và cho $\alpha \mapsto \aleph_\alpha$. Chứng minh cho $\neg$CH cần chúng ở đâu?
2. Vì sao không có một bảng như thế này cho dự án của Mục 12.6?
3. Cụm từ “$\omega_2$ của $M$” xuất hiện trong con đường nào trong hai con đường, và trong con đường kia, cái gì đứng ở chỗ đó?
:::
