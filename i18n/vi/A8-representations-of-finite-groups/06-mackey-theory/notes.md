---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/06-mackey-theory/notes.md
source_hash: "2263f771"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1887, Frobenius nghiên cứu các lớp kép của hai nhóm con [@frobenius1887]. Năm 1937, Clifford chứng minh rằng thu hẹp của một biểu diễn bất khả quy về một nhóm con chuẩn tắc là tổng của các liên hợp với cùng một bội, đó là @thm:mck-clifford [@clifford1937]. Năm 1951, Mackey phân tích thu hẹp của một biểu diễn cảm sinh theo các lớp kép, và đưa ra phép thử @thm:mck-criterion [@mackey1951]. Năm 1907, Jordan và Schur tính các đặc trưng của các nhóm tuyến tính bậc $2$ trên các trường hữu hạn [@jordan1907; @schur1907]. Năm 1951, Steinberg dựng biểu diễn bậc $q^{n(n-1)/2}$ của nhóm tuyến tính tổng quát trên một trường hữu hạn từ tác động của nhóm này lên các cờ không gian con [@steinberg1951]. Các bài báo năm 1956 và 1957 của ông mở rộng nó cho các nhóm khác.

## Đi tiếp từ đây

Chương 7 dùng công thức Mackey cho một nhóm con $H$ với $H \cap sHs^{-1} = 1$ với mọi $s \notin H$, và chứng minh định lý của Frobenius về các nhóm như vậy. Chương 8 dùng công thức Mackey cho các nhóm con Young và lý thuyết Clifford cho phép thu hẹp từ $S_n$ về $A_n$. Phương pháp của Mục 6.6, với các xuyến, các nhóm con parabolic và các đặc trưng cusp, là điểm khởi đầu của lý thuyết đặc trưng của các nhóm hữu hạn kiểu Lie.

Trong Mathlib [@mathlib2026], lớp kép $HaK$ là `DoubleCoset.doubleCoset a H K`, tập $H \backslash G / K$ là `DoubleCoset.Quotient`, và `DoubleCoset.iUnion_quotToDoubleCoset` nói rằng các lớp kép phủ $G$. @exr:mck-lean-double-coset dùng `DoubleCoset.mem_doubleCoset_self`. Công thức Mackey, định lý Clifford và các đặc trưng của $\mathrm{GL}_2$ trên một trường hữu hạn chưa có trong Mathlib.

## Sách khác

[@serre1977, Sections 7.3, 7.4, 8.1 and 8.2] chứng minh công thức Mackey, tiêu chuẩn bất khả quy, các kết quả của Clifford về nhóm con chuẩn tắc và phương pháp nhóm nhỏ. [@fultonharris1991, Section 5.2] dựng bảng của $\mathrm{GL}_2$ trên một trường hữu hạn với cả bốn họ và các giá trị của chúng. [@isaacs1976, Chapter 6] phát triển lý thuyết Clifford sâu hơn. [@curtisreiner1962] chứng minh các định lý của Mackey về thu hẹp và về tích tensor cho các môđun trên một trường bất kỳ.
