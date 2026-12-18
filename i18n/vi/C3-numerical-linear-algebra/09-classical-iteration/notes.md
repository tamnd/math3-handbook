---
title: Ghi chú
source: content/C3-numerical-linear-algebra/09-classical-iteration/notes.md
source_hash: "9ae959dd"
translator: agent
reviewed_by: ""
---

## Lịch sử

L. F. Richardson đã tính các ứng suất trong một con đập xây năm 1911 bằng phép lặp mang tên ông, và ông thay đổi bước từ lượt này sang lượt kế tiếp [@richardson1911]. P. Stein và R. L. Rosenberg đã so sánh Jacobi và Gauss-Seidel cho các ma trận lặp không âm năm 1948 [@stein1948]. A. M. Ostrowski đã đưa ra các ma trận M năm 1937 [@ostrowski1937].

S. P. Frankel [@frankel1950] và D. M. Young, trong luận án năm 1950 của ông được công bố năm 1954 [@young1954], đã đưa ra phép giảm dư với một hệ số cố định cho các máy tính điện tử đầu tiên. Young đã định nghĩa tính chất A và thứ tự nhất quán, và chứng minh hệ thức của @thm:cit-young. J. W. Sheldon đã đề xuất dạng đối xứng năm 1955 [@sheldon1955]. G. H. Golub và R. S. Varga đã phân tích phương pháp bán lặp Chebyshev năm 1961 và so sánh nó với SOR [@golubvarga1961]. Varga đã đưa ra các phép tách chính quy năm 1960, và cuốn sách năm 1962 của ông [@varga2000] đã biến chúng và các định lý so sánh thành công cụ chính, với lý thuyết các ma trận không âm đứng đằng sau.

## Đi tiếp từ đây

Các phương pháp cổ điển hiếm khi là toàn bộ bộ giải, nhưng chúng sống tiếp như các thành phần của những phương pháp khác. Chương 12 dựng phương pháp gradient liên hợp, phương pháp tìm được một đa thức ít nhất tốt bằng đa thức của @sec:cit-chebyshev, mà không cần cận nào của phổ. Chương 13 dùng Jacobi, SSOR và các phương pháp khối làm bộ tiền điều kiện. Hiệu ứng làm trơn của @fig:cit-smoothing là cơ sở của phương pháp đa lưới, mà C10 Phương trình đạo hàm riêng số phát triển, và ở đó các lượt Gauss-Seidel là bộ làm trơn. Ma trận M trở lại trong tính ổn định của các lược đồ rời rạc cho khuếch tán, qua nguyên lý cực đại của @sec:cit-m-matrices.

## Sách khác

Varga [@varga2000] là cuốn sách kinh điển về phép tách, ma trận M và lý thuyết của Young. Hageman và Young [@hagemanyoung1981] trình bày tăng tốc Chebyshev và việc ước lượng $\omega$ trong thực hành. Saad [@saad2003] trình bày các phương pháp cổ điển như một bước đầu đến các phương pháp Krylov. Greenbaum [@greenbaum1997] so sánh tốc độ của chúng với tốc độ của các phương pháp Krylov.
