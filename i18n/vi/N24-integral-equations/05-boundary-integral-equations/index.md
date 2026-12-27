---
title: "Phương trình tích phân biên cho phương trình Laplace"
source: content/N24-integral-equations/05-boundary-integral-equations/index.md
source_hash: "11ac0ee0"
translator: agent
reviewed_by: ""
---

Nhiệt độ trong một tấm phẳng không đổi theo thời gian, và ta biết nhiệt độ trên biên của tấm. Nhiệt độ tại một điểm bên trong bằng bao nhiêu? Ta phải tìm một hàm điều hòa trong một miền hai chiều. Chương này tìm hàm ấy từ một hàm trên biên, mà biên chỉ có một chiều. @fig:layr-ellipse là một ví dụ với 32 điểm trên biên.

::: figure fig:layr-ellipse {fig=n24-layr-ellipse width=0.8}
Một elip với 32 nút trên biên, và các đường mức của hàm điều hòa $e^x \cos y$ ở bên trong. Chương trình của @sec:layr-opening chỉ biết các giá trị của hàm tại 32 nút.
:::

Ý tưởng này đã có từ lâu. Các điện tích phân bố trên một đường cong có một thế vị, và thế vị này điều hòa ở ngoài đường cong. Vì vậy ta tìm một phân bố cho các giá trị đúng trên biên. Điều kiện này là một phương trình tích phân trên đường cong. Với một đường cong trơn và một lớp kép các điện tích, nhân của phương trình liên tục, và định lý luân phiên Fredholm quyết định phương trình có nghiệm hay không. Bằng cách này, ta giải bài toán với các giá trị cho trước trên biên, ở bên trong và ở bên ngoài, và bài toán với một thông lượng cho trước qua biên.

Nửa sau của chương nghiên cứu toán tử $K$ của phương trình này. Có đúng một phân bố của một điện tích đơn vị trên đường cong cho một thế vị là hằng ở bên trong. Phân bố ấy xác định một con số, dung lượng lôgarit của đường cong. Toán tử $K$ không đối xứng, nhưng trở thành đối xứng khi ta dùng một tích vô hướng thứ hai. Vì vậy mọi trị riêng của $K$ đều là số thực, và chuỗi cổ điển của Carl Neumann hội tụ. Mục cuối chuyển sang các mặt trong $\mathbb{R}^3$ và các đường cong có điểm gãy.

## Mục tiêu

Sau chương này bạn có thể:

- viết một hàm điều hòa thành tổng của hai thế vị có mật độ trên biên;
- tính các giới hạn của thế vị lớp kép và của thế vị lớp đơn từ hai phía của một đường cong;
- đưa bài toán Dirichlet và bài toán Neumann, trong và ngoài, về các phương trình loại hai, và nói được khi nào các phương trình này có nghiệm;
- viết một chương trình ngắn giải một phương trình như vậy, và biết kết quả của chương trình tốt ở những chỗ nào;
- tìm mật độ cân bằng và dung lượng lôgarit của một hình tròn và của một elip;
- chứng minh rằng các trị riêng của $K$ là số thực, tính chúng cho một elip, và giải bài toán Dirichlet bằng một chuỗi hội tụ;
- nói được những bước nào thay đổi trên một mặt trong $\mathbb{R}^3$, và điều gì hỏng tại một điểm gãy.

## Kiến thức cần có

Công cụ chính là định lý luân phiên Fredholm cho các nhân kỳ dị yếu (@thm:fdet-weak-compact, @thm:fdet-alternative). Từ N2 bạn cần định lý Green ở dạng có thông lượng (@prop:green-flux-form), định lý đường cong Jordan (@thm:jordan-curve) và định lý hàm ngược (@thm:inverse-function). Từ N5 bạn cần định lý giá trị trung bình, nguyên lý cực đại và tính duy nhất trong bài toán Dirichlet (@thm:harm-mean-value, @thm:harm-maximum, @cor:harm-uniqueness).

@sec:layr-neumann-poincare dùng phổ của một toán tử compact và công thức Gelfand (@thm:fred-spectrum, @thm:sptr-gelfand). @sec:layr-surfaces dùng các toán tử Fredholm, định lý hàm ẩn và định lý Arzelà-Ascoli (@def:fred-operator, @prop:fred-ideal, @thm:implicit-function, @thm:asc-arzela-ascoli). Từ N6 bạn cần định lý hội tụ đơn điệu và định lý hội tụ bị trội, tích phân phụ thuộc tham số, tọa độ cực và phép đổi biến (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-parameter-derivative, @thm:cvar-polar, @thm:cvar-change-of-variables).

Các hàm nhận giá trị phức, trừ khi trong bài có chữ “thực”. Phát biểu của @thm:harm-maximum dành cho hàm thực, và ta dùng kết quả ấy cho phần thực và cho phần ảo. Một hàm được gọi là điều hòa trên một tập mở thì có các đạo hàm liên tục mọi cấp trên tập ấy. Ký hiệu $\nabla$ là gradient, và dấu chấm là tích vô hướng không có liên hợp phức.
