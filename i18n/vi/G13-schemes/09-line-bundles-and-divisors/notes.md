---
title: "Ghi chú"
source: content/G13-schemes/09-line-bundles-and-divisors/notes.md
source_hash: "3c06cd2d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dedekind và Weber xây dựng lý thuyết các hàm đại số một biến bằng các iđêan, theo cùng cách như lý thuyết các số đại số [@dedekindweber1882]. Các ước của họ là những ước đầu tiên thuộc loại trong chương này: các tích của các điểm của một đường cong. Weil viết nền tảng của hình học đại số trên một trường bất kỳ, với các đa tạp trừu tượng và một lý thuyết giao [@weil1946]. Serre đưa ra các bó $\mathcal{O}(n)$ cho các đa tạp và chứng minh rằng một bó mạch lạc có đủ lát cắt sau một phép xoắn bậc lớn [@serre1955]. Định lý này là hình mẫu cho @def:lbd-ample. Auslander và Buchsbaum chứng minh rằng mỗi vành địa phương chính quy có sự phân tích duy nhất [@auslanderbuchsbaum1959]. Vậy trên một lược đồ chính quy, mỗi ước Weil là một ước Cartier.

Grothendieck đưa ra các dạng tổng quát trong phần thứ hai của bộ *Éléments* [@grothendieck1961a]. Mệnh đề 4.2.3 mô tả các ánh xạ đến một phân thớ xạ ảnh bằng các thương khả nghịch, và @thm:lbd-maps là trường hợp của một môđun tự do. Các định nghĩa 4.4.2 và 4.5.3 đưa ra các bó rất dồi dào và các bó dồi dào, và @thm:lbd-ample nằm trong Mệnh đề 4.5.10. Claborn chứng minh rằng mỗi nhóm abel là nhóm lớp của một miền Dedekind [@claborn1966]. Kleiman sửa một cách mô tả phổ biến về bó $\mathcal{K}$ trên các lược đồ không nguyên [@kleiman1979].

## Đi tiếp từ đây

Chương 10 định nghĩa bó chính tắc của một lược đồ trơn, và ước của nó trên một đường cong là ước chính tắc của G7 (Chương 9). Chương 12 dùng bậc của các phân thớ đường trên các thớ của một họ. A10 có đối đồng điều của các bó. Ở đó $\operatorname{Pic}(X)$ trở thành một nhóm đối đồng điều, và @eq:lbd-cocycle là điều kiện đối chu trình của nó. Tiêu chuẩn Serre quyết định tính dồi dào bằng sự triệt tiêu của đối đồng điều.

Trong Mathlib [@mathlib2026], `CommRing.Pic` là nhóm Picard của một vành, và `ClassGroup.equivPic` là @prop:lbd-dedekind cho một miền nguyên. Cấp dọc theo một điểm có đối chiều một là `AlgebraicGeometry.Scheme.ord`. Các ước Weil là `AlgebraicGeometry.AlgebraicCycle.weilDivisors`, một phần của các chu trình đại số. Ta không tìm thấy @thm:lbd-intersection, @thm:lbd-maps, @thm:lbd-ample hay nhóm lớp của mặt nón trong thư viện này.

## Sách khác

Hartshorne có các ước trong Chương II, Mục 6, và các bó dồi dào trong Mục 7 [@hartshorne1977]. Các ước Weil của ông nằm trên một lược đồ nguyên, tách, Noether và chính quy ở đối chiều một. Lược đồ này không nhất thiết chuẩn tắc. Görtz và Wedhorn trình bày các ước trong Chương 11 và các bó dồi dào trong Chương 13 [@gortzwedhorn2010]. Vakil có nhiều ví dụ về các nhóm lớp và về các ánh xạ đến không gian xạ ảnh [@vakil2025]. Eisenbud có phần đại số của các môđun khả nghịch và các ước trong Chương 11 [@eisenbud1995]. Stacks Project có các bó dồi dào trên các lược đồ không nhất thiết Noether [@stacksproject2026].
