---
title: "Ghi chú"
source: content/C17-convex-analysis/05-monotone-operators/notes.md
source_hash: "d055016c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1970, Rockafellar nghiên cứu dưới vi phân của một hàm lồi chính thường nửa liên tục dưới trên một không gian Banach thực [@rockafellar1970b]. Ông chứng minh rằng nó là một toán tử đơn điệu cực đại, và cũng là một toán tử đơn điệu tuần hoàn cực đại. Ông đã phát biểu cả hai kết quả trong một bài báo trước đó. Ông viết rằng H. Brezis tìm ra một lỗ hổng trong các chứng minh ấy, vì một phiếm hàm $x^*$ phụ thuộc vào $\varepsilon$ có thể lớn lên không bị chặn khi $\varepsilon \downarrow 0$. Bài báo năm 1970 lấp lỗ hổng đó bằng một phương pháp khác. Với các hàm hữu hạn và liên tục khắp nơi, Rockafellar dùng một kết quả trước đó của Minty về gradient của một hàm lồi. @thm:mxmn-subdifferential là trường hợp không gian Hilbert, và @thm:mxmn-rockafellar phát biểu các kết quả trong không gian Banach.

Bačák truy nguồn gốc của thuật toán điểm gần kề đến Martinet, đến Rockafellar, và đến Brezis và Lions [@bacak2013]. Ông viết rằng năm 1976 Rockafellar hỏi phương pháp này có luôn hội tụ theo chuẩn không [@rockafellar1976], và rằng Güler trả lời là không [@guler1991, Corollary 5.1]. Peypouquet và Sorin viết rằng Güler đã dùng ví dụ của Baillon [@peypouquetsorin2009, Section 7]. Các chứng minh cổ điển trong không gian Hilbert không dùng tính đơn điệu Fejér, và Bačák ghi công cho Combettes về nhận xét rằng dãy điểm gần kề đơn điệu Fejér. Bačák chứng minh sự hội tụ yếu của cả dãy điểm gần kề và dòng gradient trong các không gian có độ cong không dương. Ông dẫn ví dụ của Baillon như một dòng hội tụ yếu nhưng không hội tụ theo chuẩn [@baillon1978].

Svaiter viết rằng Douglas và Rachford đề xuất phương pháp của họ cho phương trình Poisson rời rạc hóa, với $A$ và $B$ là các dạng rời rạc của $-\partial^2/\partial x^2$ và $-\partial^2/\partial y^2$ [@svaiter2018; @douglasrachford1956]. Lions và Mercier mở rộng nó cho hai toán tử đơn điệu cực đại [@lionsmercier1979]. Trong trường hợp tổng quát, họ chứng minh sự hội tụ yếu của một dãy liên quan, và nghiệm thu được từ giải thức của $B$ tại giới hạn của dãy đó. Svaiter lưu ý rằng một giải thức không nhất thiết liên tục yếu, nên điều này không cho sự hội tụ yếu của dãy bóng. Ông chứng minh sự hội tụ đó vào năm 2011, khoảng 30 năm sau [@svaiter2011], và ông đưa ra một chứng minh ngắn hơn vào năm 2018 [@svaiter2018]. Chứng minh của chúng ta cho @thm:mxmn-douglas-rachford lấy từ chứng minh ngắn hơn đó bổ đề về hai đồ thị, mà Svaiter ghi công cho Bauschke. Nó dùng @thm:mxmn-krasnoselskii-mann thay cho ước lượng Fejér của ông. Cả hai chứng minh đều dùng định lý Minty [@minty1962] và bổ đề Opial [@opial1967].

## Đi tiếp từ đây

Chương 6 định nghĩa dưới vi phân cho các hàm không lồi. Trong hữu hạn chiều, C4 xây dựng các phương pháp gần kề và các phương pháp tách trên các ánh xạ của chương này (@def:prox-gradient-method). Định lý Browder-Minty là một công cụ chuẩn cho các phương trình elliptic tựa tuyến tính, như trong @ex:mxmn-p-laplacian. Các dòng của @sec:mxmn-flow là dạng phi tuyến của các nửa nhóm trong định lý Hille-Yosida.

## Sách khác

Bauschke và Combettes trình bày toán tử đơn điệu, giải thức, ánh xạ trung bình hóa và các phương pháp tách trong một không gian Hilbert thực, với nhiều ví dụ [@bauschkecombettes2017]. Brezis trình bày trường hợp tuyến tính, với các toán tử đơn điệu cực đại và định lý Hille-Yosida, trong một cuốn sách về giải tích hàm và phương trình đạo hàm riêng [@brezis2011]. Simons viết một cuốn sách về toán tử đơn điệu [@simons2008]. Reich và Simons chứng minh định lý mở rộng Kirszbraun-Valentine bằng đối ngẫu Fenchel và một dạng tương tự của hàm Fitzpatrick [@reichsimons2005]. Barbu và Precupanu trình bày các hàm lồi và tối ưu trong các không gian Banach [@barbuprecupanu2012].
