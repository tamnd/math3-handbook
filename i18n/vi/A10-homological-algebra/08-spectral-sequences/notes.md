---
title: "Ghi chú"
source: content/A10-homological-algebra/08-spectral-sequences/notes.md
source_hash: "b2098e7b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leray phát minh ra các bó và các dãy phổ cùng một lúc, vào cuối Thế chiến thứ hai, để nghiên cứu đối đồng điều của một ánh xạ liên tục. Ông công bố chúng trong các bài ngắn năm 1946, trong đó bài thứ nhất [@leray1946] đưa ra các bó và bài tiếp theo đưa ra dãy phổ. Cũng trong năm đó, Lyndon độc lập tìm ra những nét chính, trong luận án của ông về đối đồng điều của một nhóm có một nhóm con chuẩn tắc. Năm 1947, theo một gợi ý của Cartan, Koszul thấy rằng phần đại số chỉ cần một phức có lọc. Luận án năm 1951 của Serre, về đồng điều của các không gian thớ, cho thấy phương pháp này làm được nhiều đến đâu. Về các sự kiện này, chúng tôi theo [@weibel1999]. Tên gọi cũng ổn định một cách chậm chạp. Koszul viết về một dãy các đồng điều, và tên *suite spectrale* là của Serre [@mccleary1999]. Một bài báo năm 1950 của Leray vẫn còn có *anneau spectral* trong nhan đề.

Massey định nghĩa các cặp khớp năm 1952 [@massey1952]. Zeeman chứng minh một định lý so sánh [@zeeman1957]. Các dãy phổ có vô hạn tầng cần sự cẩn thận với các giới hạn. Bài báo của Boardman về sự hội tụ có điều kiện được chuyền tay dưới dạng bản thảo từ năm 1981 và được đăng năm 1999 [@boardman1999].

## Đi tiếp từ đây

Chương 9 xây dựng trực tiếp các trang của một phức có lọc, và chỉ ra rằng chúng trùng với các trang của cặp khớp. Khi đó hai bộ lọc của một phức kép cho hai dãy phổ. Chẳng hạn, nếu phức kép nằm ở góc phần tư thứ nhất, thì chúng có cùng giới hạn. Chương 10 có dãy phổ Grothendieck cho hợp thành của hai hàm tử. Cuốn sách đang được lên kế hoạch G10 (Lý thuyết đồng luân) dùng dãy phổ Serre cho một thớ hóa, và ở đó các tích của @sec:spsq-extension giúp tìm các vi phân.

Mathlib [@mathlib2026] có cấu trúc `CategoryTheory.SpectralSequence`, với một trang cho mỗi $r \geq r_0$ và các đẳng cấu @eq:spsq-next-page là dữ liệu. `CohomologicalSpectralSequence` và `E₂CohomologicalSpectralSequence` cố định các song bậc @eq:spsq-bidegree. Mathlib xây dựng những dãy như vậy từ các *đối tượng phổ* của nó, chứa đối đồng điều của mọi thương $F^pC/F^{p'}C$. Chúng tôi không tìm thấy cặp khớp nào ở đó.

## Sách khác

[@weibel1994] có một chương về dãy phổ với nhiều bài tập, và trình bày sự hội tụ của các dãy không bị chặn. [@mccleary2001] là cả một cuốn sách về chủ đề này, với các dãy phổ của tôpô làm trung tâm. [@cartaneilenberg1956] đã lập ra đại số đồng điều như một ngành, và các chương cuối của nó trình bày các dãy phổ.
