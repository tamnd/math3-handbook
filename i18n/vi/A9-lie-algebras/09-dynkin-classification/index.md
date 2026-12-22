---
title: "Sơ đồ Dynkin và phép phân loại"
source: content/A9-lie-algebras/09-dynkin-classification/index.md
source_hash: "108846c8"
translator: agent
reviewed_by: ""
---


Có bao nhiêu đại số Lie đơn? Vô số, nhưng danh sách của chúng ngắn. Nó có bốn dãy vô hạn, và ta đã biết chúng: các ma trận có vết $0$, và các ma trận bảo toàn một dạng đối xứng hoặc một dạng thay phiên. Ngoài ra chỉ còn đúng năm đại số nữa. Mỗi đại số trong danh sách được mô tả bằng một đồ thị nhỏ, và @fig:dynk-opening cho thấy tất cả các đồ thị ấy.

::: figure fig:dynk-opening {fig=a9-dynk-opening width=1}
Các sơ đồ Dynkin liên thông: bốn dãy ở bên trái và năm sơ đồ riêng lẻ ở bên phải. Các đỉnh được đánh số như trong sách của Bourbaki. Một mũi tên chỉ về phía nghiệm ngắn hơn.
:::

Chương này chứng minh rằng danh sách ấy đầy đủ. Trước hết một cơ sở nghiệm của hệ nghiệm trở thành một ma trận các số nguyên, và ma trận trở thành một đồ thị. Sau đó hình học phẳng và một bất đẳng thức chỉ để lại chín kiểu đồ thị. Cuối cùng ta trở về từ các đồ thị đến các đại số. Cho bước này ta cần một định lý của Serre, được phát biểu mà không chứng minh. Kết quả là cột mốc của tập này.

## Mục tiêu

Sau chương này, bạn có thể:

- viết ra ma trận Cartan và sơ đồ Dynkin của một cơ sở nghiệm, và đọc cái này từ cái kia;
- chứng minh rằng ma trận Cartan xác định hệ nghiệm;
- chứng minh rằng mọi sơ đồ Dynkin liên thông thuộc một trong các kiểu $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ và $G_2$;
- dựng các hệ nghiệm $F_4$, $E_8$, $E_7$ và $E_6$ bằng tọa độ, và tìm các nghiệm cao nhất;
- viết ra các hệ thức Serre của một ma trận Cartan, và nói định lý Serre khẳng định điều gì;
- phát biểu phép phân loại các đại số Lie đơn, và nói những bước nào của chứng minh bị cuốn sách này bỏ qua;
- giải thích các đẳng cấu giữa những đại số cổ điển có hạng nhỏ;
- nhận ra các sơ đồ kiểu A, D và E trong một bài toán về quiver.

## Kiến thức cần có

Từ Chương 7 bạn cần [[root-system|hệ nghiệm]], [[root-system-base|cơ sở nghiệm]], dây nghiệm (@prop:rsys-strings), cách dựng các nghiệm dương (@prop:rsys-add-simple), [[irreducible-root-system|hệ nghiệm bất khả quy]] và các ví dụ cổ điển (@prop:rsys-classical). Từ Chương 6 bạn cần các không gian nghiệm, các bản sao của $\mathfrak{sl}_2$ trong chúng và định lý về các [[cartan-subalgebra|đại số con Cartan]] (@thm:rtsp-conjugacy). Mục 9.7 dùng đại số Lie tự do (@def:pbw-free) của Chương 10, và chương ấy không phụ thuộc vào chương này. Từ A1 bạn cần ma trận [[positive-definite|xác định dương]] (Chương 12). Mục 9.9 nhắc đến [[quiver|quiver]] từ A6 (Chương 1).

## Quy ước

Như trong Chương 7, $\Phi$ là một hệ nghiệm trong một không gian euclid $E$, và $\langle v, \alpha \rangle = 2(v, \alpha)/(\alpha, \alpha)$ tuyến tính theo $v$. Một cơ sở nghiệm $\Delta$ đi kèm với một thứ tự $\alpha_1, \dots, \alpha_n$ của các phần tử của nó, và $n$ là hạng. Mọi đại số Lie đều hữu hạn chiều, trừ khi bài viết nói khác. Ta đánh số các nghiệm đơn của mỗi kiểu như Bourbaki [@bourbaki1968]. Trong $B_n$, $C_n$, $D_n$ đây là thứ tự của @prop:rsys-classical, và trong $G_2$ nghiệm $\alpha_1$ ngắn.
