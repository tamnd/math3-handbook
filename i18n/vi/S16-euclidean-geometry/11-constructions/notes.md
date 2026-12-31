---
title: "Ghi chú"
source: content/S16-euclidean-geometry/11-constructions/notes.md
source_hash: "7f276ac4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ba tiên đề đầu tiên của Euclid là các quy tắc của chương này [@heath1908, Volume 1]. Chúng cho phép ta vẽ một đường thẳng từ một điểm bất kỳ đến một điểm bất kỳ, kéo dài một đường thẳng, và vẽ một đường tròn với tâm bất kỳ và bán kính bất kỳ. Mệnh đề I.1 dựng tam giác đều của @prop:cns-equilateral, và nó coi giao điểm của hai đường tròn là điều hiển nhiên, như @pit:cns-euclid-gap giải thích. Mệnh đề I.2 đặt tại một điểm cho trước một đoạn thẳng bằng một đoạn thẳng cho trước. Nhiều người đọc hiểu rằng compa của Euclid khép lại khi nó rời khỏi trang giấy, nên nó không mang được một độ dài đi chỗ khác [@joyce1996i2]. Mệnh đề I.2 cho thấy compa như vậy vẫn sao chép được một đoạn thẳng, và sau mệnh đề này hai loại compa làm được cùng một việc.

Ba bài toán cổ điển đã có từ rất lâu. Một bức thư mà Eutocius chép lại, và tự nhận là của Eratosthenes, kể câu chuyện sau. Một lời sấm truyền bảo người dân Delos làm một bàn thờ lớn gấp đôi, và họ không làm được. Heath cho rằng bức thư không phải của Eratosthenes, nhưng Theon xứ Smyrna có trích một câu chuyện tương tự từ một cuốn sách của Eratosthenes [@heath1921v1]. Hippocrates xứ Chios, ở thế kỷ V trước Công nguyên, đưa bài toán về việc tìm hai độ dài $x$ và $y$ với $a : x = x : y = y : 2a$, và Menaechmus giải bài toán này bằng những đường cong về sau được gọi là các đường conic [@oconnor1999m]. Hippias dùng một đường cong đặc biệt, đường quadratrix, để chia ba một góc bất kỳ, và các nhà hình học sau này dùng chính đường cong đó để cầu phương hình tròn [@oconnor1999hp]. Archimedes chỉ ra rằng diện tích hình tròn bằng diện tích của tam giác vuông có hai cạnh góc vuông là bán kính và chu vi đường tròn [@heath1897]. Vậy cầu phương hình tròn là cùng một bài toán với dựng một độ dài bằng chu vi đường tròn. Phép chia ba góc của @rem:cns-neusis nằm trong *Sách các bổ đề*. Cuốn sách này chỉ còn lại bản tiếng Ả Rập, và nó được cho là của Archimedes, nhưng một số phần của nó được viết muộn hơn. Heath kể chi tiết tất cả những câu chuyện này [@heath1921v1, Chapter VII].

Năm 1637, Descartes mở đầu cuốn *Hình học* của mình bằng phép tính số học với các độ dài [@descartes1637]. Ông chọn một đơn vị, dựng tích và thương của hai độ dài bằng các tam giác đồng dạng, như ở @prop:cns-fourth, và căn bậc hai bằng một nửa đường tròn, như ở @prop:cns-root. Sau đó ông viết mỗi bài toán thành một phương trình. Đây là ý tưởng của @rem:cns-only-these, và là khởi đầu của hình học tọa độ ở Chương 12.

Ngày 30 tháng 3 năm 1796, khi mới mười tám tuổi, Carl Friedrich Gauss ghi vào nhật ký rằng đa giác đều 17 cạnh dựng được [@oconnor1996b]. Ông trình bày lý thuyết về đa giác đều ở Phần VII của cuốn sách về lý thuyết số [@gauss1801]. Ông nói rằng một đa giác đều $n$ cạnh dựng được khi và chỉ khi $n$ bằng một lũy thừa của 2 nhân với các số nguyên tố Fermat khác nhau. Ông chứng minh rằng các đa giác này dựng được, nhưng không công bố chứng minh rằng các đa giác khác không dựng được. Pierre Wantzel đưa ra chứng minh đó vào năm 1837, trong cùng một bài báo ngắn mà ở đó ông chứng minh rằng không thể gấp đôi hình lập phương và không thể chia ba một góc [@wantzel1837]. Bài toán cầu phương hình tròn phải chờ đến năm 1882, khi Ferdinand von Lindemann chứng minh rằng $\pi$ không là nghiệm của một phương trình đa thức với hệ số nguyên [@lindemann1882]. Chứng minh của ông dùng phương pháp mà Charles Hermite đã dùng năm 1873 cho số $e$ [@oconnor2001l].

Những bộ dụng cụ khác cũng cho cùng các điểm. Năm 1672 Georg Mohr và năm 1797 Lorenzo Mascheroni chỉ ra rằng mỗi điểm dựng được bằng thước thẳng và compa cũng tìm được chỉ bằng compa [@oconnor2004mo; @oconnor2004ma]. @exr:cns-compass-double là một bước đầu tiên. Jean-Victor Poncelet đề xuất năm 1822, và Jakob Steiner chứng minh năm 1833, rằng chỉ cần thước thẳng nếu lúc đầu đã có sẵn một đường tròn và tâm của nó [@oconnor2009s]. Một thước có vạch cho ta nhiều hơn: với phép neusis, ta có thể chia ba một góc và dựng $\sqrt[3]{2}$ [@heath1921v1].

## Đi tiếp đến đâu

Chương 12 đặt hệ tọa độ trên mặt phẳng. Một đường thẳng trở thành một phương trình bậc nhất và một đường tròn trở thành một phương trình bậc hai, và giao điểm của các đường thẳng và đường tròn được tìm bằng cách giải các phương trình này. Đây là nửa đầu của chứng minh mệnh đề đảo của @thm:cns-field, đã phác thảo ở @rem:cns-only-these. Nửa sau, và chứng minh của @thm:cns-impossible, cần đến bậc của một mở rộng trường. A5, Chương 1 giới thiệu khái niệm này, và A5, Chương 3 đưa ra các chứng minh. Chứng minh rằng $\pi$ là số siêu việt dùng giải tích, và nó nằm trong các sách về lý thuyết số.

Các đường trung trực và các đường phân giác của @sec:cns-basic dẫn đến các điểm đặc biệt của tam giác ở Chương 9. Phép dựng tam giác ở @prop:cns-sss-exists là nửa “tồn tại” của định lý về trường hợp bằng nhau c.c.c ở Chương 2: trường hợp c.c.c nói rằng ba cạnh xác định tam giác, còn Tiên đề 8 nói rằng tam giác đó có tồn tại.

## Các sách khác

Kiselev [@kiselev2006] trình bày các phép dựng hình cơ bản từ sớm và dùng chúng để giải nhiều bài toán dựng hình, với các bước phân tích, cách dựng, chứng minh và biện luận số nghiệm. Hadamard [@hadamard2008] có một loạt dài các bài toán dựng hình khó. Jacobs [@jacobs2003] dạy các phép dựng hình cẩn thận và có nhiều hình vẽ. Courant và Robbins [@courant1996, Chapter III] chứng minh rằng ba bài toán không giải được mà chỉ dùng đến đa thức, và họ cũng giải thích các phép dựng chỉ bằng compa. Hartshorne [@hartshorne2000] nghiên cứu các tiên đề của Euclid và Hilbert, tiên đề nói rằng hai đường tròn cắt nhau, và trường các độ dài dựng được, ở trình độ đại học.
