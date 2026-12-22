---
title: "Ghi chú"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/notes.md
source_hash: "aebdbc19"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. H. Young chặn các hệ số Fourier với các số mũ $p' = 4, 6, \dots$ [@young1912] bằng một tích chập: $\lVert \hat f \rVert_4^2 = \lVert f * f \rVert_2 \le \lVert f \rVert_{4/3}^2$. Hausdorff xử lý mọi $p' \ge 2$ [@hausdorff1923]. Năm 1926 M. Riesz chứng minh tính lồi của lôgarit của chuẩn, cho các dạng song tuyến tính và các số mũ với $p_j \le q_j$ [@rieszm1926]. Năm 1939 học trò của ông là Thorin mở rộng định lý cho các vô hướng phức và cả hình vuông [@thorin1939]. Luận án năm 1948 của Thorin có chứng minh bằng các hàm giải tích trong một dải, và các định lý tổng quát hơn [@thorin1948].

Marcinkiewicz công bố định lý của mình trong một bài ngắn hai trang năm 1939 [@marcinkiewicz1939]. Ông mất trong chiến tranh, và Zygmund công bố các chứng minh năm 1956 [@zygmund1956]. Định lý của Stein về các họ giải tích cũng ra đời năm đó [@stein1956]. Stein và Weiss chứng minh định lý về các hàm chỉ thị năm 1959 [@steinweiss1959], và Hunt nghiên cứu các không gian $L^{p,q}$ [@hunt1966]. Trước đó, năm 1950, Lorentz đã đưa ra các không gian loại này [@lorentz1950].

Hardy và Littlewood nghiên cứu các tích phân phân thứ trên đường thẳng năm 1928 [@hardylittlewood1928], và Sobolev nghiên cứu trường hợp $\mathbb{R}^n$ năm 1938 [@sobolev1938]. Chứng minh ở đây là của Hedberg [@hedberg1972]. Babenko tìm ra hằng số tốt nhất của bất đẳng thức Hausdorff-Young với $p' = 4, 6, \dots$ năm 1961 [@babenko1961], và Beckner tìm ra nó với mọi $p$ [@beckner1975].

## Đi tiếp từ đây

Chương 3 dùng @thm:hip-restricted cho biến đổi Hilbert, và Chương 4 dùng @thm:hip-marcinkiewicz cho các tích phân kỳ dị. Chương 10 dùng nó cho các trung bình trên mặt cầu, và Chương 11 cần @thm:hip-hls cho định lý Stein và Tomas.

## Sách khác

Trong [@grafakos2014, Chapter 1] có cả hai định lý và các không gian Lorentz. Trong [@steinweiss1971, Chapter V] có các định lý của chương này cùng với bản sắp xếp lại, còn [@stein1970, Chapter V] có tích phân phân thứ và các không gian Sobolev.

Mathlib có định lý ba đường thẳng dưới tên `Complex.HadamardThreeLines.norm_le_interpStrip_of_mem_verticalClosedStrip` [@mathlib2026]. Nó không có định lý nào trong hai định lý nội suy. Dự án Carleson riêng biệt trong Lean có một phiên bản của định lý Marcinkiewicz.
