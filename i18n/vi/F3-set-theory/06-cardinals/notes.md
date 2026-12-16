---
title: Ghi chú
source: content/F3-set-theory/06-cardinals/notes.md
source_hash: "383b2f04"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1878, Georg Cantor chứng minh rằng một hình vuông và một đoạn thẳng có cùng lực lượng, tức là có nhiều điểm như nhau [@cantor1878]. Cùng bài báo đó phát biểu giả thuyết continuum. Trình bày cuối cùng của ông về lý thuyết này, bộ *Beiträge*, định nghĩa bản số của một tập là cái còn lại khi ta trừu tượng hóa khỏi bản chất và thứ tự của các phần tử của nó [@cantor1895]. Phần thứ nhất định nghĩa tổng và tích của các bản số và chứng minh các luật của chúng. Nó định nghĩa lũy thừa bằng các phép phủ một tập bởi một tập khác, tức là các hàm của @def:crd-power. Bằng các khai triển nhị phân, nó chứng tỏ rằng lực lượng của continuum là $2^{\aleph_0}$, như trong @prop:crd-continuum. Mục 6 của nó giới thiệu bản số siêu hạn nhỏ nhất $\aleph_0$, bản số của tập các bản số hữu hạn. Phần thứ hai năm 1897 chứng tỏ rằng lớp số thứ hai, tập các số thứ tự đếm được, có bản số kế tiếp $\aleph_1$ [@cantor1897].

Năm 1906, Gerhard Hessenberg chứng minh rằng $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$, trong cuốn *Grundbegriffe der Mengenlehre* của ông [@hessenberg1906]. Năm 1915, Friedrich Hartogs chứng minh rằng mỗi tập có một tập được sắp thứ tự tốt không đơn ánh vào nó [@hartogs1915]. Ông làm việc trong hệ tiên đề Zermelo, không có tiên đề chọn và không có tiên đề thay thế, nên tập được sắp thứ tự tốt của ông không phải là một số thứ tự von Neumann. Trong cùng bài báo, ông chứng tỏ rằng nếu hai tập bất kỳ so sánh được về lực lượng, thì mỗi tập có thể được sắp thứ tự tốt. Năm 1924, Alfred Tarski chứng minh rằng nếu $A \times A \approx A$ với mỗi tập vô hạn $A$, thì tiên đề chọn đúng [@tarski1924].

## Đi tiếp từ đây

Chương 7 chứng minh rằng tiên đề chọn cho mỗi tập một thứ tự tốt, nhờ đó mỗi tập có một bản số, và chứng minh lại @thm:crd-union-bound bằng bổ đề Zorn. Chương 8 định nghĩa độ đồng cuối của một số thứ tự. Nó chứng tỏ rằng $\aleph_{\alpha + 1}$ là bản số chính quy còn $\aleph_\omega$ là bản số kỳ dị, chứng minh định lý König $\kappa < \kappa^{\operatorname{cf} \kappa}$, vốn phát triển từ @exr:crd-aleph-omega-power, và suy ra $2^{\aleph_0} \ne \aleph_\omega$. Chương 8 cũng phát biểu giả thuyết continuum và dạng suy rộng của nó, cùng những gì đã biết về tính độc lập của chúng.

Trong giải tích, các phép đếm của @sec:crd-beth chứng tỏ rằng phần lớn các hàm từ $\mathbb{R}$ vào $\mathbb{R}$ không liên tục, và phần lớn các tập con của $\mathbb{R}$ không mở.

## Sách khác

Cuốn *Set Theory* của T. Jech [@jech2003, Chapter 3] trình bày số học bản số, với định lý Hessenberg và thứ tự tốt chính tắc trên các cặp. Cuốn *Set Theory* của K. Kunen [@kunen2011] và cuốn *Elements of Set Theory* của H. Enderton [@enderton1977] trình bày cùng nội dung với nhịp độ chậm hơn.
