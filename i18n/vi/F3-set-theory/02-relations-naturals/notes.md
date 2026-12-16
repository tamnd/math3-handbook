---
title: Ghi chú
source: content/F3-set-theory/02-relations-naturals/notes.md
source_hash: "a5419ede"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài luận năm 1888 của Dedekind [@dedekind1888] dựng các số tự nhiên từ các tập và các ánh xạ. Một xích của một ánh xạ $\varphi$ là một tập $K$ với $\varphi[K] \subseteq K$ (§37), và xích của một tập $A$ là giao của các xích chứa $A$ (§44). Một hệ mà ông gọi là *einfach unendlich* là xích của một phần tử dưới một ánh xạ đơn ánh không nhận phần tử đó làm giá trị (§71). Đây là một hệ Peano, và định nghĩa của $\omega$ trong @def:zrel-omega có cùng dạng. Dedekind chứng minh định lý định nghĩa bằng quy nạp (§126), chính là @thm:zrel-recursion, và ông chứng minh rằng hai hệ như vậy bất kỳ đều đẳng cấu (§132). Để có một hệ vô hạn, ông dùng toàn thể mọi thứ có thể là đối tượng của tư duy của ông (§66), một lập luận mà các tiên đề của Chương 1 thay thế (@exr:zrel-dedekind-chains). Các lát cắt của ông trên các số hữu tỉ, từ bài luận năm 1872 [@dedekind1872], chính là các lát cắt của Mục 2.7.

Tiên đề vô hạn năm 1908 của Zermelo [@zermelo1908] đòi hỏi một tập chứa tập rỗng và chứa $\{a\}$ với mỗi phần tử $a$ của nó. Vì vậy các số tự nhiên của ông là $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$, v.v. Phép kế tiếp $x \cup \{x\}$ của chương này là của von Neumann, và Chương 3 kể lịch sử các số thứ tự của ông.

Cuốn sách năm 1914 của Hausdorff [@hausdorff1914] định nghĩa cặp có thứ tự của $a$ và $b$ nhờ hai đối tượng thêm $1$ và $2$, khác nhau và khác $a$ và $b$. Bài báo năm 1921 về thứ tự của Kuratowski [@kuratowski1921] mô tả một thứ tự trên một tập bằng một họ các tập con của nó, theo hướng của Hessenberg và Hartogs. Ông lấy cặp có thứ tự với phần tử thứ nhất $a$ là lớp gồm các tập $\{a, b\}$ và $\{a\}$, chính là cặp của @def:zrel-kuratowski-pair. Trong một chú thích, ông so sánh nó với định nghĩa của Hausdorff, mà ông thấy kém tiện hơn. @exr:zrel-kuratowski-order đi theo ý tưởng của ông.

## Đi tiếp từ đây

Chương 3 định nghĩa số thứ tự là các tập bắc cầu được sắp tốt bởi $\in$. Các số tự nhiên của Mục 2.4 là các số thứ tự hữu hạn, và $\omega$ là số thứ tự vô hạn đầu tiên. Chương 4 mở rộng quy nạp và đệ quy từ $\omega$ lên mọi số thứ tự và mọi quan hệ bị chặn dưới tốt, với các xấp xỉ của @fig:zrel-recursion-approx. Chương 5 định nghĩa số học số thứ tự bằng đệ quy siêu hạn, với các quy tắc của Mục 2.6 là trường hợp hữu hạn. Chương 7 chứng minh rằng tích của các tập khác rỗng là khác rỗng chỉ khi có tiên đề chọn. Chương 11 quay lại `ZFSet.funs` và `Ordinal.toZFSet` trong Lean.

## Sách khác

Cuốn *Elements of Set Theory* của H. Enderton [@enderton1977] dựng các cặp, quan hệ, hàm, $\omega$ và các hệ số trong các chương 3 đến 5 của nó, chi tiết hơn chương này. Cuốn *Naive Set Theory* của P. Halmos [@halmos1960] trình bày các cặp, quan hệ, hàm và các số tự nhiên trong những mục ngắn, theo lối không hình thức. Bài luận của Dedekind [@dedekind1888] ngắn, và bản dịch tiếng Anh của nó được cung cấp miễn phí.
