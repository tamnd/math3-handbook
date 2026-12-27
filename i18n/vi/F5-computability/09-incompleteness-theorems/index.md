---
title: "Các định lý bất toàn của Gödel"
source: content/F5-computability/09-incompleteness-theorems/index.md
source_hash: "26e115e9"
translator: agent
reviewed_by: ""
---

F2 đã chứng minh các định lý bất toàn bằng bổ đề đường chéo, tức một câu nói về chính nó. Chương này chứng minh lại chúng từ bài toán dừng. Tập dừng $K$ là c.e. và không quyết định được. Một tập c.e. được định nghĩa bởi một công thức $\Sigma_1$, và $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng. Vậy một lý thuyết phi mâu thuẫn có tập tiên đề c.e. mà quyết định mọi câu thì sẽ quyết định được $K$. @fig:ginc-opening đặt hai con đường cạnh nhau.

::: figure fig:ginc-opening {fig=f5-ginc-opening width=1.0}
Hai con đường dẫn tới tính bất toàn. F2 đi qua hàm $\beta$, tính biểu diễn được và bổ đề đường chéo để tới một câu nói “Tôi không chứng minh được”. Chương này đi qua định nghĩa $\Sigma_1$ của các tập c.e. và tính $\Sigma_1$-đầy đủ để tới các tập không tách được của Chương 8. Cả hai đều kết thúc ở dạng Rosser của định lý thứ nhất.
:::

Cũng các công cụ đó chứng minh định lý biểu diễn đã phát biểu trong F2, và chúng cho thấy số học và các số nguyên có lý thuyết không quyết định được. Với một định lý của Julia Robinson, mà ta phát biểu không chứng minh, điều tương tự đúng với các số hữu tỉ. Các công cụ đó còn cho định lý Löb về tính khả chứng và định lý Tennenbaum nói rằng không mô hình không chuẩn nào của $\mathsf{PA}$ tính được.

Gói Go `examples/F5/arith` biến một chương trình thanh ghi thành công thức $\Sigma_1$ của đồ thị của nó, dựng và kiểm tra một nhân chứng từ một lần chạy, tìm nhân chứng cho các câu $\Sigma_1$ nhỏ và chạy cuộc đua của Rosser.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các công thức $\Sigma_1$ và chứng minh rằng $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng;
- viết lần chạy của một chương trình thanh ghi thành một công thức $\Sigma_1$, và chứng minh rằng các tập c.e. chính là các tập $\Sigma_1$;
- chứng minh rằng mọi hàm tính được đều biểu diễn được trong $\mathsf{Q}$;
- suy ra định lý bất toàn thứ nhất ở dạng Rosser từ các tập không tách được bằng tập quyết định được, và chứng tỏ rằng các chân lý của số học không là c.e.;
- chứng tỏ rằng $\mathsf{Q}$ không quyết định được một cách cốt yếu, và chuyển tính không quyết định được sang các lý thuyết khác bằng các phép diễn giải;
- suy ra định lý Löb và định lý thứ hai từ các điều kiện suy dẫn được;
- chứng minh rằng không mô hình không chuẩn nào của $\mathsf{PA}$ có phép cộng tính được.

## Kiến thức cần có

Từ F2 bạn cần các công thức bị chặn (@def:pa-delta-zero, @prop:pa-delta-zero-absolute), $\mathsf{Q}$ và $\mathsf{PA}$ (@def:pa-robinson, @prop:pa-numerals), nguyên lý tràn (@thm:pa-overspill), hàm $\beta$ của Gödel (@def:inc-beta, @thm:inc-beta), phép biểu diễn trong $\mathsf{Q}$ (@def:inc-representable), bổ đề đường chéo (@thm:inc-diagonal), vị từ khả chứng (@def:inc-provability-predicate) và các phép diễn giải (@def:dfn-interpretation). Từ Chương 6 bạn cần $K$ (@def:halt-halting-set) và chương trình phổ dụng (@alg:halt-universal). Từ Chương 8 bạn cần các tập c.e. (@def:cenum-ce), định lý phần bù (@thm:cenum-complement), các lý thuyết (@thm:cenum-theories, @prop:cenum-complete-decidable) và các tập không tách được (@thm:cenum-inseparable).
