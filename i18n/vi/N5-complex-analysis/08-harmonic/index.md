---
title: Hàm điều hòa và bài toán Dirichlet trong đĩa
source: content/N5-complex-analysis/08-harmonic/index.md
source_hash: "cfa0350c"
translator: agent
reviewed_by: ""
---

Hãy đun nóng một tấm kim loại mỏng có hình một cái đĩa. Giữ một cung của mép đĩa ở nhiệt độ $1$ và phần còn lại của mép ở nhiệt độ $0$, rồi chờ. Nhiệt độ $u$ ổn định về một trạng thái dừng. Ở trạng thái dừng, mỗi điểm có nhiệt độ bằng trung bình nhiệt độ của các điểm xung quanh nó, và $u$ là một [[harmonic-function|hàm điều hòa]]: $\Delta u = 0$ bên trong đĩa. Câu hỏi là tìm $u$ từ các giá trị của nó trên mép. @fig:harm-opening cho thấy câu trả lời.

::: figure fig:harm-opening {fig=n5-harm-opening width=0.5}
Nhiệt độ dừng $u$ trong đĩa đơn vị khi cung $0 < \theta < 2\pi/3$ của mép được giữ ở $1$ và phần còn lại của mép ở $0$. Các đường cong là các đường mức $u = 0.1, 0.2, \dots, 0.9$. Mỗi đường là một cung của một đường tròn đi qua hai đầu $1$ và $e^{2\pi i/3}$ của cung nóng. Tại tâm, $u(0) = 1/3$, phần của mép bị đun nóng.
:::

Đây là bài toán Dirichlet: tìm một hàm điều hòa trong một miền và có các giá trị cho trước trên biên. Giải tích phức giải được bài toán này cho đĩa. Lý do là các hàm điều hòa trong mặt phẳng là phần thực của các hàm chỉnh hình. Mục đầu tiên chứng minh điều này trên các miền đơn liên, và chứng tỏ rằng nó sai với $\log |z|$ trên mặt phẳng thủng.

Từ công thức tích phân Cauchy ta có tính chất giá trị trung bình: giá trị tại tâm của một đĩa là trung bình của các giá trị trên mép của nó. Nguyên lý cực đại suy ra từ đó, và cùng với nó là tính duy nhất của nghiệm. Công thức giá trị trung bình có một dạng có trọng số cho mọi điểm của đĩa. Trọng số là nhân Poisson, và công thức với trọng số này là tích phân Poisson. Nó cho nghiệm của bài toán Dirichlet trong đĩa với mỗi hàm liên tục trên mép.

Ba mục cuối rút ra các hệ quả. Bất đẳng thức Harnack chặn một hàm điều hòa dương trên một đĩa bằng giá trị của nó tại tâm. Một hàm liên tục có tính chất giá trị trung bình là hàm điều hòa, và điều này dẫn tới nguyên lý phản xạ Schwarz. Mục cuối chuyển sang vật lý: nhiệt độ, thế điện và dòng chảy của một chất lỏng quanh một cái đĩa.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một liên hợp điều hòa của một hàm điều hòa, và nói khi nào nó tồn tại;
- dùng tính chất giá trị trung bình và nguyên lý cực đại để chứng minh tính duy nhất cho bài toán Dirichlet;
- giải bài toán Dirichlet trong đĩa bằng tích phân Poisson, và tìm một hàm chỉnh hình từ phần thực của nó;
- dùng bất đẳng thức Harnack và nguyên lý phản xạ;
- mô tả một dòng chảy phẳng bằng một thế phức;
- tính tích phân Poisson bằng công thức hình thang, và so sánh nó với phương pháp giảm dư trên một lưới.

## Kiến thức cần có

Từ N2 bạn cần [[laplacian|toán tử Laplace]] và hàm điều hòa (@def:harmonic), cùng với toán tử Laplace trong tọa độ cực (@eq:hder-polar-laplacian). Từ N3 bạn cần sự kiện một hàm tuần hoàn liên tục là giới hạn đều của các đa thức lượng giác (@cor:sw-trigonometric). Từ Chương 1 bạn cần [[cauchy-riemann-equations|phương trình Cauchy-Riemann]] (@thm:hol-cr-sufficient, @cor:hol-harmonic-parts). Từ Chương 3 bạn cần nguyên hàm trên một [[simply-connected-region|miền đơn liên]] (@thm:cint-simply-connected) và tích phân trên đường tròn (@prop:cint-circle-powers). Từ Chương 4 bạn cần [[cauchy-integral-formula|công thức tích phân Cauchy]], các hệ số Taylor (@eq:cif-coefficients), tích phân với tham số chỉnh hình (@prop:cif-integral-holomorphic) và [[identity-theorem|định lý đồng nhất]].
