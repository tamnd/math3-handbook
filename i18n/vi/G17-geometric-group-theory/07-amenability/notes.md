---
title: "Ghi chú"
source: content/G17-geometric-group-theory/07-amenability/notes.md
source_hash: "0fc6f5ec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hausdorff [@hausdorff1914], rồi Banach và Tarski [@banachtarski1924], cắt một mặt cầu và một hình cầu thành hữu hạn mảnh và dựng từ đó hai bản sao. Trước đó, Banach đã chứng tỏ rằng điều như vậy không thể xảy ra trên đường thẳng và trong mặt phẳng [@banach1923]. Năm 1929, von Neumann thấy rằng lý do nằm ở nhóm các phép dời hình, và ông nghiên cứu các nhóm có một độ đo bất biến [@vonneumann1929c]. Tarski chứng minh rằng nghịch lý là trở ngại duy nhất [@tarski1938]. Bổ đề hôn nhân bắt nguồn từ Hall [@hall1935].

Følner đặc trưng các nhóm này bằng các tập hữu hạn có biên nhỏ [@folner1955]. Day đưa ra từ *amenable* vào khoảng năm 1950, và sau đó đưa ra các nhóm amenable sơ cấp [@day1957]. Kesten chứng minh tiêu chuẩn của ông vào năm 1959, với chuẩn và với các xác suất quay lại [@kesten1959], [@kesten1959b]. Chou chứng tỏ rằng lớp các nhóm sơ cấp nhỏ hơn lớp các nhóm amenable nếu có một nhóm xoắn amenable, hữu hạn sinh và vô hạn [@chou1980]. Grigorchuk tìm ra một nhóm như vậy [@grigorchuk1985]. Các nhóm đầu tiên không amenable và không có nhóm con tự do hạng $2$ là của Olshanskii [@olshanskii1980] và Adian [@adian1983].

## Đi tiếp từ đây

Chương 8 xét các nhóm có tính chất (T), và chúng khác xa các nhóm amenable: một nhóm amenable có tính chất này là hữu hạn. G30 dùng các nhóm amenable và các nhóm có tính chất (T) để nghiên cứu các dàn.

N16 định nghĩa một nhóm amenable là một nhóm đếm được có các tập hữu hạn $F_n$ sao cho $|gF_n \mathbin{\triangle} F_n| / |F_n| \to 0$ với mỗi $g$. Ở đó, nhóm nhân từ bên trái. Với một nhóm hữu hạn sinh, đây là định nghĩa của ta cho các tập $F_n^{-1}$. Một phần tử sinh thay đổi một tập không quá hai lần biên của nó, và một tích của $k$ phần tử sinh thay đổi không quá $2k$ lần biên đó. N51 xét các nhóm compact địa phương, và P4 xét các bước ngẫu nhiên.

## Sách khác

Druţu và Kapovich xét các nhóm amenable và các phân tích nghịch lý trong [@drutukapovich2018, Chapters 17 and 18], còn Löh trong [@loh2017, Chapter 9]. Tomkowicz và Wagon theo dõi lịch sử từ nghịch lý đến các nhóm [@tomkowiczwagon2016]. Về các nhóm compact địa phương và các biểu diễn unita, hãy xem Bekka, de la Harpe và Valette [@bekka2008, Appendix G].

Mathlib có các bộ lọc Følner với tên `IsFoelner`, và `IsFoelner.amenable` là một nửa của @thm:amen-measure [@mathlib2026]. Trường hợp hữu hạn của @lem:amen-marriage với một bạn ghép là `Finset.all_card_le_biUnion_card_iff_exists_injective`. Ta không tìm thấy tiêu chuẩn Kesten và định lý Tarski ở đó.
