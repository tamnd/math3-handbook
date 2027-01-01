---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/notes.md
source_hash: "e2b92ec9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1971 Bernstein, Gelfand và Gelfand nghiên cứu các môđun của một đại số Lie nửa đơn được sinh bởi một vectơ trọng cao nhất [@bernstein1971]. Năm 1976 họ định nghĩa phạm trù các môđun mà nay được gọi là $\mathcal{O}$ [@bernstein1976]. Năm 1974 Kac liên hệ các đại số afin với các đồng nhất thức Macdonald và hàm $\eta$ Dedekind [@kac1974]; Chương 7 và Chương 8 quay lại vấn đề này. Năm 1984 Kac và Peterson tìm ra một dạng Hermite phản biến trên $\mathfrak{g}(A)$, với $A$ đối xứng hóa được, xác định dương trên mọi không gian nghiệm. Từ đó họ suy ra một dạng như vậy trên mỗi môđun khả tích $L(\Lambda)$ [@kacpeterson1984b]. @sec:ihwm-unitary đi theo đúng hai bước đó. Trong một bài báo khác năm 1984, họ liên hệ các đặc trưng của các môđun trọng cao nhất khả tích của các đại số afin với các hàm theta và các dạng môđula [@kacpeterson1984].

## Đi tiếp từ đây

Chương 7 chứng minh công thức đặc trưng của $L(\Lambda)$ với $\Lambda \in P_+$. Chương 8 rút ra từ nó các đồng nhất thức Macdonald và Jacobi. Chương 9 dựng đại số Virasoro trên các môđun $L(\Lambda)$ có mức dương. Chương 10 biến các đặc trưng của chúng thành các hàm. Chương 11 dựng $L(\Lambda_0)$ bằng các toán tử đỉnh.

Trong Mathlib [@mathlib2026], `IsSl2Triple h e f` nói rằng $h$, $e$, $f$ thỏa mãn các hệ thức của $\mathfrak{sl}_2$, và `IsSl2Triple.HasPrimitiveVectorWith` mô tả một vectơ bị $e$ triệt tiêu (@exr:ihwm-lean-primitive). Mathlib không có môđun Verma và không có phạm trù $\mathcal{O}$.

## Sách khác

[@kac1990, Chapter 3] viết về các biểu diễn khả tích và nhóm Weyl. Chương 9 của sách đó viết về các môđun trọng cao nhất, và Chương 10 và 11 viết về các môđun trọng cao nhất khả tích: công thức đặc trưng, các trọng và tính unita. [@carter2005, Chapters 19 and 20] viết về các biểu diễn của các đại số Kac-Moody đối xứng hóa được và afin. Với một đại số nửa đơn, các đối tượng này có trong A9: các môđun Verma của @def:hwm-verma và các đặc trưng của @def:wchf-formal-character.

## Cùng trao đổi

1. Chứng minh của @thm:ihwm-integrable không cần dạng bất biến nào, nhưng chứng minh của @thm:ihwm-complete-reducibility và của @thm:ihwm-unitary thì cần. Bước nào của mỗi chứng minh dùng dạng?
2. Môđun phụ hợp của một đại số afin là khả tích, nhưng nó không phải là một tổng trực tiếp của các môđun $L(\mu)$: nó có tâm là một môđun con không có phần bù. Giả thiết nào của @thm:ihwm-complete-reducibility không được thỏa mãn?
3. Hãy giải thích cho một người bạn vì sao $L(\Lambda_0)$ có chiều vô hạn, trong khi mỗi bản sao $\mathfrak{s}_i$ của $\mathfrak{sl}_2$ tác động lên nó như lên một tổng của các môđun có chiều hữu hạn.
4. Dự án nhỏ: dùng chương trình `examples/A20/hwmodule` để kéo dài dãy $1, 2, 5, 10$ của $L(\Lambda_0)$ cho $A_2^{(1)}$, và so sánh nó với số các cặp phân hoạch.
