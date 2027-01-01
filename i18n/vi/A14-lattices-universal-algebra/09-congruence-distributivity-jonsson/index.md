---
title: "Các đa tạp có tương đẳng phân phối và bổ đề Jónsson"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/index.md
source_hash: "1c1a6ea0"
translator: agent
reviewed_by: ""
---

Mọi dàn đều có dàn tương đẳng phân phối. Chương này hỏi điều gì xảy ra khi mọi đại số của một đa tạp có tính chất này. Jónsson tìm ra câu trả lời gồm hai phần. Thứ nhất, một đa tạp như thế có các hạng thức thỏa mãn một danh sách đặc biệt các đồng nhất thức, và các hạng thức này quyết định tính chất đó. Thứ hai, trong một đa tạp như thế sinh bởi một lớp $\mathcal{K}$, mỗi đại số bất khả quy trực tiếp con đến từ $\mathcal{K}$ qua các siêu tích, các đại số con và các ảnh đồng cấu. Khi $\mathcal{K}$ là một tập hữu hạn các đại số hữu hạn, các siêu tích không thêm gì mới. Nhờ đó ta tìm ra đáy của dàn các đa tạp dàn, như @fig:jns-opening cho thấy. Sau đó chương thêm tính giao hoán của các tương đẳng và đi đến các định lý của Pixley và của Baker và Pixley. Các định lý này mô tả các phép toán hạng thức của một đại số hữu hạn bằng các đại số con của các lũy thừa của nó.

::: figure fig:jns-opening {fig=a14-jns-opening width=0.6}
Đáy của dàn các đa tạp dàn. Đa tạp tầm thường nằm dưới $\mathsf{V}(\mathbf{2})$, đa tạp các dàn phân phối. Chỉ có đúng hai đa tạp phủ $\mathsf{V}(\mathbf{2})$, cụ thể là $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$, và mỗi đa tạp lớn hơn chứa một trong hai đa tạp đó.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh đặc trưng của Jónsson cho các đa tạp có tương đẳng phân phối bằng các hạng thức, và tìm các hạng thức như thế cho dàn và đại số Boole;
- xây dựng các tích rút gọn và các siêu tích của các đại số, và dùng bổ đề Zorn để tìm các siêu lọc bên trong một họ các tập;
- chứng minh bổ đề Jónsson, và dùng nó để liệt kê các thành viên bất khả quy trực tiếp con của đa tạp sinh bởi một dàn hữu hạn;
- chứng minh rằng $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ là hai đa tạp duy nhất phủ đa tạp các dàn phân phối;
- chứng minh định lý Pixley về các đa tạp số học và liên hệ của nó với định lý phần dư Trung Hoa;
- chứng minh định lý của Baker và Pixley, và dùng nó để quyết định một đại số hữu hạn có là nguyên thủy hay không.

## Kiến thức cần có

Từ F2, bạn cần [[boolean-algebra|đại số Boole]], [[ultraproduct|siêu tích]] và [[los-theorem|định lý Łoś]] (@def:lsk-ultraproduct, @thm:lsk-los). Từ F3, bạn cần [[set-filter|bộ lọc]] và [[set-ultrafilter|siêu lọc]] trên một tập (@def:club-filter, @def:club-ultrafilter) và [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn). Từ A4, bạn cần [[ring-chinese-remainder|định lý phần dư Trung Hoa]] cho vành (@thm:rcrt-crt) và định lý nội suy cho đa thức (@thm:rcrt-interpolation). Từ Chương 2, bạn cần [[distributive-lattice-representation|biểu diễn dàn phân phối]] và tiêu chuẩn Birkhoff (@thm:mdi-birkhoff-criterion). Từ Chương 6, bạn cần [[congruence-lattice|dàn tương đẳng]] và [[subdirectly-irreducible-algebra|đại số bất khả quy trực tiếp con]] (@prop:alc-si-monolith, @thm:alc-birkhoff-subdirect). Từ Chương 7, bạn cần [[variety-of-algebras|đa tạp]], [[term-operation|phép toán hạng thức]] và [[relatively-free-algebra|đại số tự do]] (@thm:hsp-free-universal). Từ Chương 8, bạn cần [[congruence-permutable-variety|đa tạp có tương đẳng giao hoán]] và cách đọc ra các đồng nhất thức từ một đại số tự do (@lem:mlc-substitution, @thm:mlc-malcev).
