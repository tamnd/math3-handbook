---
title: Ghi chú
source: content/N7-functional-analysis/02-hilbert-spaces/notes.md
source_hash: "83a2b193"
translator: agent
reviewed_by: ""
---

## Lịch sử

David Hilbert nghiên cứu các phương trình tích phân với nhân đối xứng như giới hạn của các hệ phương trình tuyến tính, trong một loạt sáu bài báo bắt đầu từ năm 1904 [@hilbert1904]. Bài báo thứ tư, năm 1906, nghiên cứu các dạng tuyến tính và dạng toàn phương theo vô hạn biến, bị chặn trên các dãy có tổng bình phương hữu hạn [@hilbert1906]. Không gian này ngày nay là $\ell^2$.

Jørgen Gram trực giao hóa lần lượt từng hàm một vào năm 1883, để khai triển chúng thành chuỗi bằng phương pháp bình phương tối thiểu [@gram1883]. Erhard Schmidt đưa quá trình này về dạng hiện nay trong luận án của ông, in năm 1907 [@schmidt1907]. Năm 1908 ông mô tả các dãy bình phương khả tổng bằng ngôn ngữ hình học, với khoảng cách, tính trực giao và phép chiếu [@schmidt1908].

Năm 1907 bốn ghi chú ngắn trên Comptes rendus đã biến $L^2$ thành một không gian hình học. Ernst Fischer chứng minh rằng $L^2$ đầy đủ [@fischer1907]. Frigyes Riesz chứng minh rằng mỗi dãy hệ số bình phương khả tổng đối với một hệ trực chuẩn đều đến từ một hàm [@riesz1907a]. Riesz và Maurice Fréchet cũng cùng lúc tìm ra rằng mỗi phiếm hàm tuyến tính bị chặn trên $L^2$ là tích trong với một hàm cố định [@riesz1907; @frechet1907]. Alfréd Haar dựng hệ các hàm bậc thang của ông trong luận án năm 1910 [@haar1910].

John von Neumann đưa ra các tiên đề của một không gian Hilbert trừu tượng năm 1930 [@vonneumann1930], và dùng nó cho cơ học lượng tử trong cuốn sách năm 1932 của ông [@vonneumann1932]. Pascual Jordan và von Neumann đặc trưng các chuẩn đến từ một tích trong bằng đẳng thức hình bình hành năm 1935 [@jordanvonneumann1935]. Peter Lax và Arthur Milgram chứng minh bổ đề của họ về các dạng song tuyến tính cưỡng bức năm 1954, để giải các phương trình parabolic [@laxmilgram1954].

## Đi tiếp từ đây

Theo @cor:hilb-dual, một không gian Hilbert là đối ngẫu của chính nó theo nghĩa của Chương 3, sai khác một phép liên hợp. Chương 4 mở rộng các phiếm hàm bằng định lý Hahn-Banach, và @prop:hilb-extension là trường hợp không gian Hilbert, khi đó phép mở rộng là duy nhất. Chương 8 định nghĩa toán tử liên hợp của một toán tử bị chặn qua @thm:hilb-riesz-frechet.

Các Chương 9 và 10 nghiên cứu các toán tử compact, và chứng minh rằng một toán tử compact tự liên hợp có một hệ trực chuẩn đầy đủ gồm các vectơ riêng. Toán tử $K$ với nhân $\min(x, t) - xt$ của @sec:hilb-riesz là ví dụ đầu tiên, với các vectơ riêng $\sqrt{2} \sin(n \pi x)$. Một tập sau về phương trình đạo hàm riêng dùng các không gian Sobolev như $H_0^1$ và @thm:hilb-lax-milgram cho các phương trình eliptic nhiều biến.

## Sách khác

[@folland1999, Chapter 5] chứng minh định lý hình chiếu, biểu diễn Riesz và đẳng thức Parseval. [@brezis2011, Chapter 5] chứng minh định lý hình chiếu cho các tập lồi đóng, các định lý Stampacchia và Lax-Milgram, và sự tồn tại của một cơ sở Hilbert. [@evans2010, Section 6.2] dùng định lý Lax-Milgram để tìm nghiệm yếu của các phương trình eliptic cấp hai.

Trong Mathlib [@mathlib2026], `parallelogram_law_with_norm` là @def:hilb-parallelogram-law, `Submodule.orthogonalProjectionOnto` là phép chiếu trực giao, và `Submodule.orthogonal_orthogonal_eq_closure` là @prop:hilb-perp-perp. Ánh xạ $y \mapsto \langle y, \cdot \rangle$ là `InnerProductSpace.toDual`. Một hệ trực chuẩn đầy đủ là một `HilbertBasis`, với `HilbertBasis.tsum_inner_mul_inner` cho đẳng thức Parseval và `exists_hilbertBasis` cho @prop:hilb-zorn. Hệ lượng giác là `fourierBasis`, và `hasSum_zeta_two` là @prop:hilb-basel. Một dạng cưỡng bức là `IsCoercive`, và `IsCoercive.continuousLinearEquivOfBilin` cho @thm:hilb-lax-milgram.
