---
title: "Những gì đã biết"
source: content/F11-homotopy-type-theory/07-truncations-and-images/09-trnc-known.md
source_hash: "daccc44a"
translator: agent
reviewed_by: ""
---

Mục này nêu tên các kết quả vượt ra ngoài chương, và nói cuốn sách này dùng các kết quả của chương ở đâu.

## Toán tử tình thái và hệ phân tích

Các phép $n$-chặt cụt là những ví dụ về toán tử tình thái. Một toán tử tình thái gán cho mỗi kiểu $A$ một kiểu $\bigcirc A$ với một ánh xạ đơn vị $A \to \bigcirc A$, và các kiểu có ánh xạ đơn vị là một tương đương giữ vai trò của các $n$-kiểu. Rijke, Shulman và Spitters phát triển lý thuyết về các hệ phân tích, các vũ trụ con phản xạ và các toán tử tình thái trong lý thuyết kiểu đồng luân [@rijkeshulmanspitters2020]. Họ dựng chúng từ một kiểu quy nạp bậc cao của phép địa phương hóa, và phân tích của @thm:trnc-image-factorization là một trường hợp riêng. Cuốn sách HoTT trình bày phân tích đó ở mỗi $n$ và khái niệm tổng quát [@hottbook2013, Sections 7.6 and 7.7].

## Các phép dựng phép chặt cụt

Chương này lấy $\lVert A \rVert_n$ làm một quy tắc với mỗi $n$. Còn có các phép dựng khác. Cuốn sách HoTT dựng $\lVert A \rVert_n$ như một kiểu quy nạp bậc cao với các trục và các nan hoa, từ các ánh xạ đi ra từ các mặt cầu [@hottbook2013, Section 7.3]. Rijke dựng ảnh của một ánh xạ như đối giới hạn của dãy các lũy thừa của nó theo phép nối, tức là phép dựng bằng phép nối [@rijke2017]. Ảnh của $A \to \mathbf{1}$ là $\lVert A \rVert$. Cũng bài báo đó dựng các thương tập hợp và các phép $n$-chặt cụt, và chứng minh một định lý về tính liên thông của phép nối cho các ánh xạ, cùng loại với @thm:trnc-join-connectivity. Voevodsky đã đưa ra một phép dựng $\lVert A \rVert$ bằng cách lượng hóa trên mọi mệnh đề [@hottbook2013, Chapter 3, Notes]. Phép dựng này chỉ cho một kiểu trong đúng vũ trụ khi có một quy tắc hạ bậc như @def:ntyp-resizing.

## Ánh xạ hằng và phép lấy dữ liệu ra khỏi phép chặt cụt

@prop:trnc-unique-choice lấy dữ liệu ra khỏi một phép chặt cụt khi dữ liệu là duy nhất. Kraus, Escardó, Coquand và Altenkirch nghiên cứu một giả thiết yếu hơn [@krausescardocoquandaltenkirch2017]. Một ánh xạ $f : X \to Y$ là hằng yếu nếu $f(x) = f(y)$ với mọi $x, y : X$.

1. Một kiểu $X$ có một ánh xạ hằng yếu $X \to X$ khi và chỉ khi nó có một ánh xạ $\lVert X \rVert \to X$ [@krausescardocoquandaltenkirch2017, Theorem 4.5]. Chứng minh dựa vào bổ đề điểm bất động của họ: các điểm bất động của một ánh xạ hằng yếu từ một kiểu vào chính nó tạo thành một mệnh đề [@krausescardocoquandaltenkirch2017, Lemma 4.1]. @exr:trnc-weakly-constant yêu cầu chứng minh này.
2. Một ánh xạ hằng yếu vào một tập hợp được phân tích qua $\lVert X \rVert$ [@krausescardocoquandaltenkirch2017, Theorem 5.4]. Với một đích không phải là tập hợp, các tác giả dẫn một phép dựng của Shulman: khi có tính đơn trị, không phải mọi ánh xạ hằng yếu đều được phân tích theo cách này [@krausescardocoquandaltenkirch2017, Section 5].

## Chương này dẫn tới đâu

Chương 8 định nghĩa các nhóm đồng luân là $\pi_k(A, a) := \lVert \Omega^k(A, a) \rVert_0$. Theo @cor:trnc-loops, nhóm này cũng là $\Omega^k(\lVert A \rVert_k, \lvert a \rvert_k)$, một không gian vòng của một phép chặt cụt. Chương 10 dùng @lem:trnc-precompose cho bổ đề liên thông của tổng nêm và dùng @cor:trnc-spheres cho các mặt cầu. Định lý Freudenthal là một phát biểu về tính liên thông của một ánh xạ, theo cách đánh số của @def:trnc-connected. Brunerie đã chứng minh $\pi_4(S^3) \simeq \mathbb{Z}/2$ trong lý thuyết kiểu đồng luân [@brunerie2016], và chứng minh của ông dùng các phép chặt cụt và các ánh xạ liên thông của chương này ở nhiều chỗ.

::: check chk:trnc-known

1. Công trình của Rijke, Shulman và Spitters cho hệ phân tích nào như một trường hợp riêng?
2. Cho $X$ là một kiểu với một ánh xạ $s : \lVert X \rVert \to X$. Hãy đưa ra một ánh xạ hằng yếu $X \to X$.
3. Vì sao nhóm đồng luân $\pi_k(A, a)$ là một tập hợp?
:::
