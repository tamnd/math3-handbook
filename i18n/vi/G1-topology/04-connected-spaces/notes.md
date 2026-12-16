---
title: Ghi chú
source: content/G1-topology/04-connected-spaces/notes.md
source_hash: "7e71039e"
translator: agent
reviewed_by: ""
---

## Lịch sử

N3 kể lại định nghĩa hiện nay của tập liên thông đã ra đời như thế nào. N. J. Lennes đưa ra nó năm 1911, cho các tập của mặt phẳng, bằng ngôn ngữ các tập tách rời [@lennes1911], và @exr:tcon-lennes so sánh dạng của ông với dạng của chúng ta. Felix Hausdorff đưa tính liên thông vào cuốn sách đầu tiên về tôpô đại cương năm 1914 [@hausdorff1914]. Ở đó ông định nghĩa các thành phần liên thông của một tập là các tập con liên thông lớn nhất của nó, và ông cũng định nghĩa các tựa thành phần, với các tập vừa mở vừa đóng thay cho các tập liên thông. Vậy cặp khái niệm của @prop:tcon-quasi cũng lâu đời như chính môn học này.

Bronisław Knaster và Kazimierz Kuratowski nghiên cứu các thành phần liên thông và các điểm cắt trong một bài báo dài năm 1921 [@knasterkuratowski1921]. Các ví dụ của họ, trong đó có những tập liên thông rã thành các điểm khi bỏ đi một điểm, cho thấy một không gian liên thông có thể khác xa một khoảng đến mức nào. Không gian cái lược và đường cong sin của nhà tôpô là các ví dụ hiền lành cùng loại. Sự kiện các thành phần liên thông và các tựa thành phần trùng nhau trong một không gian Hausdorff compact là của Šura-Bura, và [@engelking1989, Theorem 6.1.23] đưa ra nó dưới dạng của @exr:tcon-sura-bura.

## Đi tiếp từ đây

Chương 5 thêm tính compact, và cùng với nó là trường hợp của @exr:tcon-compact-quasi. Chương 12 hỏi khi nào một không gian ánh xạ là liên thông đường, tức là câu hỏi hai ánh xạ có thể nối với nhau bằng một đường đi gồm các ánh xạ hay không. Câu hỏi đó là điểm khởi đầu của lý thuyết đồng luân: G5 định nghĩa nhóm cơ bản bằng các vòng và các biến dạng của chúng, và nó phân biệt $\mathbb{R}^2$ với $\mathbb{R}^3$, điều mà tính liên thông không làm được. Trong giải tích phức, N5 làm việc trên các miền, tức các tập mở liên thông của mặt phẳng, nơi @thm:tcon-open-path-connected cho các đường đi để lấy tích phân.

## Sách khác

[@munkres2000, Chapter 3] trình bày các không gian liên thông và liên thông đường, các thành phần liên thông, các thành phần liên thông đường và tính liên thông địa phương, với không gian cái lược và đường cong sin của nhà tôpô trong phần bài tập. [@engelking1989, Chapter 6] trình bày sâu về tính liên thông, với các tựa thành phần, các không gian không liên thông di truyền và các continuum. Mathlib gọi một không gian là liên thông khi nó là `ConnectedSpace`, và một tập là liên thông khi `IsConnected` đúng. Ảnh và tích là `IsConnected.image` và `isConnected_univ_pi`. Thành phần liên thông của một điểm là `connectedComponent`, và `connectedComponent_subset_iInter_isClopen` đặt nó vào trong tựa thành phần. Các không gian liên thông đường là `PathConnectedSpace`, các thành phần liên thông đường là `pathComponent`, và các tính chất địa phương là `LocallyConnectedSpace` và `LocallyPathConnectedSpace` [@mathlib2026].
