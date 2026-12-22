---
title: "Ghi chú"
source: content/G13-schemes/08-quasi-coherent-sheaves/notes.md
source_hash: "109749d9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính mạch lạc đến từ lý thuyết hàm nhiều biến phức. Oka [@oka1950] và Cartan [@cartan1950] nghiên cứu các iđêan và các môđun gồm các hàm chỉnh hình, và việc chuyển từ các hệ thức địa phương sang các hệ thức ở gần mỗi điểm. Cartan nói rằng Oka viết bài báo của mình vào năm 1948 mà không biết bài báo năm 1944 của Cartan. Cartan đã đọc bản thảo của Oka. Ông đưa ra một chứng minh đơn giản hơn cho định lý trong đó, rồi một định lý thứ hai. Ta không chứng minh các định lý của họ. Serre đưa các bó mạch lạc vào các đa tạp đại số với tôpô Zariski [@serre1955]. Trên một đa tạp afin, chúng là các môđun hữu hạn sinh trên vành tọa độ (No. 49, Định lý 1). Định lý 1 trong No. 55 của ông là nguồn gốc của @thm:qcoh-serre, và No. 60 có các môđun phân bậc. Grothendieck dùng các bó môđun trên một không gian bất kỳ có một bó vành, và xem chúng như một phạm trù abel [@grothendieck1957]. Với phổ của một vành bất kỳ, @thm:qcoh-affine là Định lý 1.4.1 của bộ *Éléments* [@grothendieck1960]. Mục 9.4 ở đó có việc mở rộng các bó tựa mạch lạc. Một chứng minh sơ cấp của định lý trong @exr:qcoh-line-bundles-sum là của Hazewinkel và Martin [@hazewinkelmartin1982].

## Đi tiếp từ đây

Chương 9 nghiên cứu các bó tự do địa phương hạng $1$ và các ánh xạ đến không gian xạ ảnh mà chúng cho. Chương 10 biến các vi phân thành một bó tựa mạch lạc, và Chương 11 hỏi khi nào một bó là phẳng trên cơ sở. A10 có đối đồng điều của các bó, và nó đo những gì các lát cắt toàn cục làm mất.

Trong Mathlib [@mathlib2026], bó của một môđun là `AlgebraicGeometry.tilde`, và `tilde.adjunction` là sự liên hợp của nó với các lát cắt toàn cục. Lớp `SheafOfModules.IsQuasicoherent` là @def:qcoh-quasi-coherent, và `isQuasicoherent_iff_isIso_fromTildeΓ` là một phần của @thm:qcoh-affine. Các iđêan của @thm:qcoh-closed nằm trong `AlgebraicGeometry.Scheme.IdealSheafData`, dưới dạng một iđêan với mỗi tập mở afin. Ta không tìm thấy @thm:qcoh-constant-rank hay @thm:qcoh-serre trong thư viện này.

## Sách khác

Hartshorne có các kết quả chính trong Chương II, Mục 5, trong đó nhiều kết quả địa phương là bài tập [@hartshorne1977]. Görtz và Wedhorn trình bày các bó tựa mạch lạc trong Chương 7, phổ tương đối trong Chương 11 và các lược đồ xạ ảnh trong Chương 13 [@gortzwedhorn2010]. Vakil định nghĩa các bó tựa mạch lạc bằng các môđun trên các tập mở afin, và đưa ra nhiều ví dụ [@vakil2025]. Stacks Project có các phát biểu tổng quát cho các không gian vành [@stacksproject2026].
