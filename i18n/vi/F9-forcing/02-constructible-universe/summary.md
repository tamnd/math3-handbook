---
title: "Tóm tắt"
source: content/F9-forcing/02-constructible-universe/summary.md
source_hash: "218ec5c8"
translator: agent
reviewed_by: ""
---

- Tập $\operatorname{Def}(A)$ gồm các tập con của $A$ mà một công thức định nghĩa trên $(A, \in)$ với tham số (@def:cstr-def). Với $A$ hữu hạn, đó là mọi tập con. Nếu $A$ còn bắc cầu thì không cần tham số nào (@prop:cstr-def-finite).
- Tập lũy thừa định nghĩa được là tuyệt đối đối với các mô hình bắc cầu của ZF không có tiên đề tập lũy thừa (@prop:cstr-def-absolute).
- Các tầng $L_\alpha$ bắt đầu với $\emptyset$, lấy $\operatorname{Def}$ tại các số thứ tự kế tiếp và lấy hợp tại các số thứ tự giới hạn (@def:cstr-l). Chúng bắc cầu, chúng thỏa $L_\alpha \cap \mathbf{Ord} = \alpha$, và $|L_\alpha| = |\alpha|$ với $\alpha$ vô hạn, không cần tiên đề chọn (@prop:cstr-levels).
- Các tập con của $\omega$ trong $L_{\omega + 1}$ là các tập số học. Tập các câu đúng của số học xuất hiện trong $L_{\omega + 2}$ (@prop:cstr-arithmetical).
- Mỗi tiên đề của ZF đúng trong $\mathbf{L}$ (@thm:cstr-zf). Tiên đề tách dùng một tầng phản chiếu một công thức (@lem:cstr-reflection).
- Lớp $\mathbf{L}$ thỏa $\mathbf{V} = \mathbf{L}$, và nó nằm trong mỗi mô hình trong (@thm:cstr-minimal). Vậy $\mathbf{V} = \mathbf{L}$ và tiên đề chọn phi mâu thuẫn tương đối với ZF (@cor:cstr-v-equals-l).
- Một tập bắc cầu trong đó câu $\sigma$ đúng là một tầng $L_\delta$ với một số thứ tự giới hạn $\delta > \omega$ (@thm:cstr-recognition). Câu này đúng trong $L_\kappa$ với mỗi $\kappa$ chính quy không đếm được (@prop:cstr-l-kappa).
- Lớp $\mathbf{L}[A]$ dùng $A$ như một câu hỏi và thỏa ZFC. Lớp $\mathbf{L}(A)$ có $A$ là một phần tử và thỏa ZF (@thm:cstr-l-of-a).
- Lớp $\mathbf{HOD}$ gồm các tập mà bản thân chúng và mọi phần tử của bao đóng bắc cầu của chúng đều có thể gọi tên bằng các số thứ tự (@def:cstr-od). ZF chứng minh rằng nó là một mô hình trong có tiên đề chọn (@thm:cstr-hod).
- Các tập con định nghĩa được của một tập hữu hạn đến từ các ô gồm những bộ, và các ô này được cắt lặp đi lặp lại (@alg:cstr-def). Với một tập bắc cầu, các cặp là đủ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Def}(A)$ | tập các tập con định nghĩa được của $A$ | @sec:cstr-definable |
| $L_\alpha$ | tầng $\alpha$ của phân cấp xây dựng được | @sec:cstr-levels |
| $\mathbf{L}$ | lớp các tập xây dựng được | @sec:cstr-levels |
| $\mathrm{Tr}$ | tập số Gödel của các câu đúng của số học | @sec:cstr-levels |
| $\mathbf{V} = \mathbf{L}$ | tiên đề về tính xây dựng được | @sec:cstr-minimal |
| $\sigma$ | câu nhận ra các tầng | @sec:cstr-recognition |
| $\mathbf{L}[A]$ | mô hình trong $N$ nhỏ nhất với $A \cap N \in N$; tập $A$ là một vị từ | @sec:cstr-relative |
| $\mathbf{L}(A)$ | mô hình trong $N$ nhỏ nhất với $A \in N$ | @sec:cstr-relative |
| $\mathrm{OD}$ | lớp các tập định nghĩa được từ số thứ tự | @sec:cstr-hod |
| $\mathbf{HOD}$ | lớp các tập định nghĩa được di truyền từ số thứ tự | @sec:cstr-hod |
