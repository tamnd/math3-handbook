---
title: Ghi chú
source: content/A5-galois-theory/02-splitting-fields/notes.md
source_hash: "dbb3c411"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn Arithmetica Universalis năm 1707 của Newton [@newton1707] đưa ra quy tắc tính tổng các lũy thừa của các nghiệm của một phương trình từ các hệ số của nó, tức là các hằng đẳng thức của @prop:splf-newton-identities. Ông không đưa ra chứng minh. Quy tắc này đã được dùng từ rất lâu trước khi định lý cơ bản về đa thức đối xứng (@thm:splf-symmetric-fundamental) có một chứng minh cho trường hợp tổng quát. @exr:splf-newton-arithmetica đưa ra một chứng minh theo tinh thần của quy tắc đó.

Vào các năm 1770 và 1771, hai công trình đã thay đổi việc nghiên cứu phương trình. Công trình Réflexions của Lagrange [@lagrange1771] hỏi vì sao các công thức đã biết cho phương trình bậc ba và bậc bốn lại đúng. Câu trả lời của ông là mỗi công thức dựa trên một biểu thức theo các nghiệm chỉ nhận ít giá trị khi các nghiệm bị hoán vị, chẳng hạn lập phương $t^3$ của @exr:splf-lagrange, biểu thức này nhận hai giá trị. Một biểu thức như vậy là nghiệm của một đa thức bậc thấp có các hệ số đối xứng, và do đó đã biết. Với phương trình bậc năm, ông không tìm được biểu thức nào loại này, và ông ngờ rằng không có biểu thức nào như vậy. Công trình của Vandermonde [@vandermonde1771], được đọc tại Viện Hàn lâm Paris năm 1770, cũng nghiên cứu các hàm đối xứng của các nghiệm, và giải $x^{11} - 1 = 0$ bằng căn thức. Cả hai ông đều xem các nghiệm là các đại lượng trừu tượng, được hoán vị bởi tính đối xứng, từ rất lâu trước khi nhóm có tên gọi.

Bản thân các nghiệm vẫn phải nằm ở đâu đó. Với Lagrange và Gauss, chúng là các số phức. Kronecker [@kronecker1887] muốn tính toán với một nghiệm mà không phải chọn một nghiệm cụ thể, và ông dựng trường $K[x]/(p)$ của @thm:splf-existence, mỗi lần một nghiệm. Phép dựng của ông áp dụng được trên mọi trường, và nhờ nó trường phân rã trở thành một đối tượng của đại số chứ không phải của giải tích. Trong lý thuyết trừu tượng về trường của Steinitz [@steinitz1910], trường phân rã là một đối tượng tự thân, được xác định sai khác một đẳng cấu như trong @thm:splf-uniqueness.

## Đi tiếp từ đây

Chương 3 dùng cận cho bậc và công thức tháp để chứng minh rằng không thể gấp đôi khối lập phương bằng thước và compa. Chương 4 hỏi khi nào một đa thức có các nghiệm phân biệt, để phép đếm của @thm:splf-aut-bound là một đẳng thức, và khi nào một mở rộng là một trường phân rã; đó là các mở rộng tách được và các mở rộng chuẩn tắc. Chương 5 chỉ ra rằng trường phân rã của $x^{p^n} - x$ trên $\mathbb{F}_p$ là trường duy nhất có $p^n$ phần tử. Chương 6 chỉ ra rằng với một trường phân rã có các nghiệm phân biệt, các nhóm con của $\operatorname{Aut}(L/K)$ tương ứng với các trường trung gian, như các nhóm con của $V_4$ tương ứng với năm trường của $\mathbb{Q}(\sqrt 2, \sqrt 3)$. Chương 10 dùng các hàm đối xứng của chương này để tính biệt thức và giải thức, và nhờ chúng tính nhóm Galois.

Gói `symmetric` được dùng lại trong Chương 10. Trong Mathlib [@mathlib2026], một đa thức tách được hoàn toàn là `Polynomial.Splits`, trường phân rã là `Polynomial.SplittingField`, và tính chất là một trường phân rã là `Polynomial.IsSplittingField`. Định lý về tính duy nhất là `Polynomial.IsSplittingField.algEquiv`. Các K-tự đẳng cấu của $L$ tạo thành nhóm `L ≃ₐ[K] L`. Đa thức đối xứng là `MvPolynomial.IsSymmetric`, các đa thức đối xứng sơ cấp là `MvPolynomial.esymm` và các tổng lũy thừa là `MvPolynomial.psum`. Kết thức là `Polynomial.resultant`.

## Sách khác

[@dummitfoote2004, Section 13.4] trình bày trường phân rã và tính duy nhất của chúng, với các ví dụ $x^3 - 2$, $x^4 - 2$ và $x^p - 1$, và Mục 14.6 của sách đó xét các hàm đối xứng và biệt thức.
