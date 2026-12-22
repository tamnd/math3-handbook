---
title: "Ghi chú"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/notes.md
source_hash: "ee954127"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1857, Riemann đặt câu hỏi có bao nhiêu hàm trên một mặt có nhiều nhất các cực điểm đơn tại $m$ điểm cho trước. Ông tìm được một cận dưới cho số hằng số tự do [@riemann1857]. Học trò của ông là Roch đã xác định con số đó vào năm 1865 [@roch1865]. Từ “ước” xuất phát từ số học. Năm 1882, Dedekind và Weber xây dựng lý thuyết này từ trường các hàm của một đường cong, không dùng đến mặt và giới hạn [@dedekindweber1882]. Ở đó các điểm trở thành các iđêan hoặc các định giá, như trong @exr:divl-dedekind-weber, và ước của các hàm đóng vai trò của các phân tích thừa số của các số. Năm 1874, Brill và Noether xử lý cùng lý thuyết này qua các nhóm điểm được cắt ra trên một đường cong phẳng bởi các đường cong khác [@brillnoether1874]. Các hệ tuyến tính xuất phát từ hướng hình học này. Weil đưa ra một chứng minh đại số của định lý Riemann-Roch trong một lá thư gửi Hasse, được in năm 1938 [@weil1938]. Năm 1955, Serre đưa bó vào hình học đại số [@serre1955].

## Đi tiếp từ đây

Chương 6 tính $l(D)$ sai khác một số hạng thứ hai: $l(D) - l(K - D) = \deg D + 1 - g$, đó là định lý Riemann-Roch. Chương 7 xác định những ước bậc $0$ nào là ước chính, với tích phân của các vi phân chỉnh hình thay cho tổng trên một xuyến. Chương 8 dùng $|n p|$ với $n$ lớn để nhúng mọi mặt Riemann compact vào một không gian xạ ảnh.

Trong Mathlib [@mathlib2026], ước của một hàm trên một tập con của $\mathbb{C}$ là `MeromorphicOn.divisor`. Các giá trị của nó là các cấp `meromorphicOrderAt`, và kiểu của nó là `Function.locallyFinsuppWithin`, tức là các hàm có giá hữu hạn địa phương. Quy tắc @eq:divl-div-product là `MeromorphicOn.divisor_mul`, cho các hàm có cấp hữu hạn tại mọi điểm. Chúng tôi không tìm thấy trong Mathlib các ước trên một mặt Riemann compact, các lớp của chúng hay không gian $L(D)$.

## Sách khác

Miranda [@miranda1995] tính toán ước, hệ tuyến tính và các ánh xạ của chúng trên nhiều ví dụ. Forster [@forster1981] làm việc với bó ngay từ đầu, và chứng minh trong Mục 29 của sách rằng mọi phân thớ đường chỉnh hình đều có một lát cắt phân hình. Griffiths và Harris [@griffithsharris1978] trình bày ước, phân thớ đường và độ cong trên các đa tạp phức với số chiều bất kỳ.
