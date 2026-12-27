---
title: "Khử lượng từ"
source: content/F8-model-theory/04-quantifier-elimination/index.md
source_hash: "aa19ce66"
translator: agent
reviewed_by: ""
---

Với những số $b$ và $c$ nào thì phương trình $x^2 + bx + c = 0$ có nghiệm? Các điểm $(b, c, x)$ thỏa mãn phương trình tạo thành một mặt cong phía trên mặt phẳng của $b$ và $c$. Một điểm $(b, c)$ của mặt phẳng thuộc câu trả lời nếu có một điểm của mặt cong nằm thẳng phía trên hoặc phía dưới điểm ấy. Vậy câu trả lời là cái bóng của mặt cong, và @fig:qelm-opening cho thấy cái bóng này trên các số thực.

::: figure fig:qelm-opening {fig=f8-qelm-opening width=0.68}
Mặt cong $x^2 + bx + c = 0$ trên các số thực, và cái bóng của mặt cong trên mặt phẳng của $b$ và $c$. Mặt cong có một nếp gấp, và bóng dừng lại ở đường cong $b^2 = 4c$ nằm dưới nếp gấp. Hình vẽ cho thấy một phần bị chặn của mặt cong, và bỏ qua trục của $x$.
:::

Ta có thể mô tả cái bóng mà không nói tới $x$: đó là tập $b^2 - 4c \geq 0$. Ta bắt đầu với công thức $\exists x \, (x^2 + bx + c = 0)$ và kết thúc với một bất đẳng thức giữa $b$ và $c$. Lượng từ không còn nữa. Để kiểm tra công thức thứ nhất với $b$ và $c$ cho trước, ta phải tìm trong mọi số thực $x$. Để kiểm tra công thức thứ hai, ta chỉ tính một số.

Một lý thuyết *có tính chất khử lượng từ* nếu ta làm được điều này với mỗi công thức. F2 đã chứng minh tính chất ấy cho các thứ tự trù mật bằng một thuật toán. Chương này đưa ra một tiêu chuẩn giúp tìm thêm nhiều ví dụ mà không cần thuật toán, và rút ra các hệ quả. Ta biết được những tập nào định nghĩa được, những phép nhúng nào là sơ cấp, và những lý thuyết nào là đầy đủ. Với các số nguyên và phép cộng, ta có một thuật toán, và ở cuối chương ta chạy thuật toán ấy.

Mục 4.1 xét cái bóng trên ba trường. Mục 4.2 tập hợp những gì mà một phép khử mang lại, và Mục 4.3 trình bày tiêu chuẩn. Mục 4.4 đòi hỏi ít hơn: mỗi phép nhúng giữa các mô hình là sơ cấp. Mục 4.5 và 4.6 xét các tập hợp, các không gian vectơ, các nhóm có thứ tự và các số nguyên. Mục 4.7 và 4.8 tìm những mô hình trong đó mọi phương trình có thể có nghiệm đều có nghiệm, và tìm các tiên đề của những mô hình này. Mục 4.9 biến chứng minh cho các số nguyên thành một chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một lượng từ tồn tại như một phép chiếu, và tìm cái bóng của một tập trong các ví dụ;
- chứng minh rằng một lý thuyết có tính chất khử lượng từ bằng cách so sánh hai mô hình của lý thuyết ấy trên một cấu trúc con chung;
- mô tả các tập định nghĩa được trong một tập vô hạn, trong một không gian vectơ và trong một nhóm chia được có thứ tự;
- chứng minh rằng một lý thuyết là đầy đủ vì có một cấu trúc nhúng được vào mọi mô hình của lý thuyết ấy;
- quyết định các câu về các số nguyên với phép cộng, bằng tay trong những trường hợp nhỏ và bằng một chương trình;
- tìm các mô hình đóng tồn tại của một lý thuyết, và quyết định trong các ví dụ xem một lý thuyết có bạn mô hình hay không.

## Kiến thức cần có

Từ F2, bạn cần định nghĩa của tính chất [[quantifier-elimination|khử lượng từ]] (@def:dfn-quantifier-elimination), việc đưa về một lượng từ (@lem:dfn-qe-one) và ví dụ về các thứ tự trù mật (@thm:dfn-dlo-qe). Mục 4.6 trả lời một câu hỏi về số học Presburger (@def:pa-presburger) mà F2 để ngỏ. Từ Chương 1, bạn cần các hằng mới (@lem:mstr-new-constants), các sơ đồ (@prop:mstr-diagram), các cấu trúc con sơ cấp nhỏ (@thm:mstr-downward) và các xích sơ cấp (@thm:mstr-elementary-chain). Mục 4.7 và 4.8 dùng các lý thuyết phổ dụng và các lý thuyết quy nạp ở Chương 2 (@thm:cpct-universal-part, @thm:cpct-chang-los-suszko), và Mục 4.4 dùng @thm:cpct-los-tarski.
