---
title: "Đại số Boole và đối ngẫu Stone"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/index.md
source_hash: "c01d0c63"
translator: agent
reviewed_by: ""
---

Một đại số Boole hữu hạn là tập lũy thừa của tập các nguyên tử của nó. Một đại số Boole vô hạn không nhất thiết là một tập lũy thừa, và các tập con hữu hạn và đối hữu hạn của $\mathbb{N}$ cho thấy điều này. Tuy vậy, các tập này là các tập vừa mở vừa đóng của một không gian compact, và @fig:stn-opening vẽ không gian đó. Chương này chứng minh rằng mỗi đại số Boole là đại số các tập vừa mở vừa đóng của một không gian compact, Hausdorff và không chiều. Sai khác một phép đồng phôi, chỉ có đúng một không gian như thế. Các đồng cấu trở thành các ánh xạ liên tục theo chiều ngược lại. Sau đó chương dùng đối ngẫu này để mô tả các đại số Boole tự do và để tìm các không gian của các đại số Boole đầy đủ. Chương cũng chứng minh rằng hai đại số Boole bất kỳ đếm được, không có nguyên tử (và có $0 \ne 1$) đều đẳng cấu với nhau.

::: figure fig:stn-opening {fig=a14-stn-opening width=0.85}
Bên trái: một số phần tử của đại số các tập con hữu hạn và đối hữu hạn của $\mathbb{N}$. Các tập $\{0\}$, $\{1\}$, $\{2\}$ là nguyên tử, và tập các số chẵn không phải là một phần tử. Bên phải: không gian $\mathbb{N} \cup \{\infty\}$, trong đó các lân cận mở của $\infty$ là các tập chứa $\infty$ và chỉ thiếu hữu hạn số tự nhiên.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng một không gian Hausdorff compact có một cơ sở gồm các tập vừa mở vừa đóng khi và chỉ khi nó hoàn toàn không liên thông;
- dựng không gian Stone của một đại số Boole từ các siêu lọc của nó, và chứng minh rằng các tập vừa mở vừa đóng của không gian đó cho lại đại số;
- dựng lại một không gian compact, Hausdorff và không chiều từ các tập vừa mở vừa đóng của nó;
- chuyển các đồng cấu, lọc, iđêan và tích hữu hạn của các đại số Boole thành các ánh xạ, tập đóng, tập mở và hợp rời của các không gian;
- mô tả đại số Boole tự do trên một tập bằng một khối lập phương Cantor;
- chứng minh bằng một lập luận qua lại rằng mỗi đại số Boole đếm được không có nguyên tử với $0 \ne 1$ đẳng cấu với đại số các tập vừa mở vừa đóng của tập Cantor;
- nhận ra các đại số Boole đầy đủ từ tôpô của các không gian Stone của chúng.

## Kiến thức cần có

Bạn cần [[boolean-algebra|đại số Boole]] (@def:bool-algebra), các [[boolean-atom|nguyên tử]] của chúng (@def:bool-atom), [[boolean-homomorphism|đồng cấu]] (@def:bool-homomorphism), [[boolean-filter|lọc]] và [[ultrafilter|siêu lọc]] (@def:bool-filter, @def:bool-ultrafilter), cùng với bổ đề siêu lọc (@thm:bool-ultrafilter-lemma) từ F2. Từ Chương 2, bạn cần lọc nguyên tố (@def:mdi-prime) và @exr:mdi-boolean. Từ G1, bạn cần [[hausdorff-space|không gian Hausdorff]] và tính compact (@thm:tcpt-fip, @thm:tcpt-homeomorphism), [[quasi-component|tựa thành phần]] (@def:tcon-quasi-component), [[product-topology|tôpô tích]] (@def:spq-product) và [[cantor-cube|khối lập phương Cantor]] (@def:tych-cantor-cube). [[cantor-set|Tập Cantor]] là tập Cantor của N3 (@def:cpt-cantor-set).
