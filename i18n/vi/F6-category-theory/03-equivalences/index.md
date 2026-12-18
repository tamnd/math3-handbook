---
title: Tương đương phạm trù
source: content/F6-category-theory/03-equivalences/index.md
source_hash: "7ce81994"
translator: agent
reviewed_by: ""
---

Khi nào hai phạm trù là như nhau? Chương 2 đã cho một câu trả lời đầu tiên: một đẳng cấu phạm trù, tức một hàm tử có một hàm tử nghịch đảo. Với các phạm trù nhỏ, đó là một đẳng cấu trong $\mathsf{Cat}$. Câu trả lời này quá chặt đối với phần lớn các trường hợp quan trọng. @fig:eqv-opening cho thấy ví dụ chính. Phạm trù $\mathrm{Mat}_K$ có một vật $n$ cho mỗi số chiều, và mỗi ma trận là một cấu xạ. Phạm trù $\mathsf{FinVect}_K$ của các không gian hữu hạn chiều có nhiều vật ở mỗi số chiều, và tất cả đều đẳng cấu với nhau. Một hàm tử từ phạm trù thứ nhất đến phạm trù thứ hai không thể có hàm tử nghịch đảo, vậy mà cả hai phạm trù đều mô tả cùng một đại số tuyến tính.

::: figure fig:eqv-opening {fig=f6-eqv-opening width=0.85}
Bên trái: phạm trù $\mathrm{Mat}_K$, với một vật $n$ cho mỗi số chiều. Bên phải: phạm trù $\mathsf{FinVect}_K$, trong đó mỗi số chiều có nhiều vật, ở đây được gom thành các lớp không gian đẳng cấu với nhau. Các mũi tên nét đứt biến $n$ thành $K^n$. Chương trình đếm, trên trường có hai phần tử và với $m, n \le 2$, các ánh xạ tuyến tính $K^m \to K^n$, và kiểm tra rằng có $2^{mn}$ ánh xạ như vậy, mỗi ma trận ứng với một ánh xạ.
:::

Cách khắc phục là đòi hỏi ít hơn. Một tương đương phạm trù là một cặp hàm tử mà các hợp thành của chúng không bằng các hàm tử đồng nhất, nhưng đẳng cấu tự nhiên với các hàm tử đồng nhất. Khi đó các vật đẳng cấu với nhau có thể cùng đi đến một vật, và một vật có thể quay về thành bất kỳ bản sao đẳng cấu nào của nó. Chương này chỉ ra rằng $\mathrm{Mat}_K$ và $\mathsf{FinVect}_K$ tương đương với nhau, rằng một tiền thứ tự tương đương với tập sắp thứ tự bộ phận gồm các lớp phần tử đẳng cấu của nó, và rằng mọi phạm trù đều tương đương với một khung. Một khung là một phạm trù con đầy có đúng một vật trong mỗi lớp vật đẳng cấu.

Một hàm tử là một phần của một tương đương khi và chỉ khi nó đầy đủ và trung thành và mỗi vật của phạm trù đích đẳng cấu với một ảnh. Tiêu chuẩn này là công cụ chính của chương. Một tương đương với một phạm trù đối là một đối ngẫu. Các tập hữu hạn đối ngẫu với các đại số Boole hữu hạn, các không gian hữu hạn chiều đối ngẫu với chính chúng qua $V \mapsto V^{*}$, và các nhóm abel hữu hạn đối ngẫu với chính chúng qua các nhóm các đặc trưng của chúng. Mục cuối hỏi một tương đương giữ lại những tính chất nào. Câu trả lời của nó là một quy tắc cho phần còn lại của cuốn sách: một khái niệm của lý thuyết phạm trù không được thay đổi khi ta thay một phạm trù bằng một phạm trù tương đương với nó.

Một gói Go tên `equiv` chia các vật của một phạm trù hữu hạn thành các lớp vật đẳng cấu, dựng một khung, kiểm tra tiêu chuẩn, và tính toán với nghịch ảnh của các tập con.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một hàm tử có phải là một đẳng cấu phạm trù hay không, và chỉ ra rằng $\mathsf{Ab}$ và $\mathsf{Mod}_{\mathbb{Z}}$ đẳng cấu với nhau;
- định nghĩa một tương đương phạm trù bằng các đẳng cấu tự nhiên $G \circ F \cong 1$ và $F \circ G \cong 1$, và nêu các tương đương lấy từ đại số tuyến tính, từ các thứ tự và từ các nhóm;
- chứng minh rằng một hàm tử là một tương đương khi và chỉ khi nó đầy đủ và trung thành và mỗi vật của phạm trù đích đẳng cấu với một ảnh;
- dựng một khung của một phạm trù, và dùng các khung để so sánh các phạm trù;
- chỉ ra rằng các tập hữu hạn đối ngẫu với các đại số Boole hữu hạn, và rằng các không gian hữu hạn chiều và các nhóm abel hữu hạn đối ngẫu với chính chúng;
- liệt kê những gì một tương đương giữ lại, và giải thích vì sao số vật không nằm trong số đó.

## Kiến thức cần có

Từ Chương 1, bạn cần [[category-isomorphism|đẳng cấu trong một phạm trù]], [[groupoid|grupoit]], phạm trù của một [[preorder|tiền thứ tự]], [[matrix-category|phạm trù ma trận]], [[opposite-category|phạm trù đối]], [[full-subcategory|phạm trù con đầy]] và [[small-category|phạm trù nhỏ]]. Từ Chương 2, bạn cần [[functor|hàm tử]], [[contravariant-functor|hàm tử phản biến]], [[fully-faithful-functor|hàm tử đầy đủ và trung thành]], [[natural-isomorphism|đẳng cấu tự nhiên]], [[functor-category|phạm trù hàm tử]] và [[category-of-categories|phạm trù các phạm trù nhỏ]]. Từ A1, bạn cần [[dimension|số chiều]] (A1, Chương 5) và [[isomorphism|đẳng cấu]] giữa các không gian vectơ (A1, Chương 6). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]], [[dual-map|ánh xạ đối ngẫu]] và [[double-dual|không gian song đối ngẫu]] (A2, Chương 3). Từ A3, bạn cần [[symmetric-group|nhóm đối xứng]] (A3, Chương 1) và [[abelian-invariant-factors|các nhân tử bất biến]] của một nhóm abel hữu hạn (A3, Chương 8). Từ A4, bạn cần [[module|môđun]] (A4, Chương 8). Từ F1, bạn cần [[power-set|tập lũy thừa]], [[preimage|nghịch ảnh]], [[equivalence-relation|quan hệ tương đương]] và [[quotient-set|tập thương]] (F1, Chương 6).
