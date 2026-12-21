---
title: Ghi chú
source: content/T4-elliptic-curves/03-torsion/notes.md
source_hash: "f2236943"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trygve Nagell chứng minh năm 1935 rằng một điểm hữu tỉ có cấp hữu hạn trên $y^2 = x^3 + ax + b$, với $a$ và $b$ nguyên, có tọa độ nguyên. Ông cũng chứng minh rằng $y = 0$ hoặc $y^2$ chia hết $4a^3 + 27b^2$ [@nagell1935]. Élisabeth Lutz chứng minh cùng định lý đó năm 1937 bằng cách làm việc trên các số $p$-adic [@lutz1937]. Phép lọc của bà theo độ lớn của các mẫu số là @thm:tors-filtration, và @exr:tors-lutz đi theo con đường của bà.

Carl Ludwig Siegel chứng minh năm 1929 rằng một đường cong có giống ít nhất 1 chỉ có hữu hạn điểm nguyên [@siegel1929]. Chứng minh của ông không cho chặn nào về độ lớn của chúng. Các điểm nguyên của $y^2 = x^3 + 17$ là một trường hợp kiểm tra cổ điển cho các phương pháp tìm mọi điểm nguyên.

Daniel Kubert viết ra, từ dạng chuẩn Tate, các họ đường cong cho mỗi nhóm trong mười lăm nhóm của @thm:tors-mazur [@kubert1976]. Barry Mazur chứng minh năm 1977 rằng không có nhóm nào khác xuất hiện [@mazur1977]. Chứng minh của ông nghiên cứu các điểm hữu tỉ của các đường cong modular $X_1(N)$, các đường cong tham số hóa những đường cong có một điểm cấp $N$.

## Đi tiếp từ đây

Chương 4 chứng minh định lý Mordell rằng $E(\mathbb{Q})$ hữu hạn sinh, nên $E(\mathbb{Q}) \cong E(\mathbb{Q})_{\mathrm{tors}} \times \mathbb{Z}^r$, và chương này tính thừa số thứ nhất. Các độ cao của Chương 4 làm chính xác lý do mẫu số của $nP$ tăng, như trong @fig:tors-filtration.

Chương 6 chứng minh chặn Hasse $|\#\tilde{E}(\mathbb{F}_p) - p - 1| \leq 2\sqrt{p}$ cho các nhóm được dùng trong @sec:tors-reduction. Chương 8 chỉ ra rằng mọi đường cong trên $\mathbb{C}$ đều đến từ một dàn, điều này hoàn tất phép đếm $\#E[n] = n^2$ của @sec:tors-division. Chương 9 đặt cặp ghép Weil lên $E[n]$ và nghiên cứu tác động Galois trên nó.

## Sách khác

[@silvermantate2015, Chapter 2] chứng minh định lý Nagell-Lutz bằng cùng phép lọc đó và cho nhiều ví dụ. [@silverman2009, Chapter VII] xét phép rút gọn trên các trường địa phương và phép lọc $E_0 \supseteq E_1$, và [@silverman2009, Section VIII.7] phát biểu định lý Mazur và dạng đầy đủ của định lý Nagell-Lutz. [@silverman2009, Chapter IX] chứng minh định lý Siegel.

Trong Mathlib [@mathlib2026], các đa thức chia là `WeierstrassCurve.ψ`, `WeierstrassCurve.φ` và `WeierstrassCurve.ψ₂`, và đa thức bậc ba của @prop:tors-order-two là `WeierstrassCurve.twoTorsionPolynomial`. Các phương trình tối tiểu và rút gọn tốt là các lớp `WeierstrassCurve.IsMinimal` và `WeierstrassCurve.HasGoodReduction`. Định lý Nagell-Lutz và định lý Mazur chưa có trong Mathlib.

## Liên kết

A3, Chương 8 định nghĩa nhóm con xoắn của một nhóm abel (@def:fab-torsion) và phân loại các nhóm abel hữu hạn (@thm:fab-structure), điều này đặt tên cho các nhóm của @thm:tors-mazur. T1, Chương 10 định nghĩa định giá $p$-adic (@def:cheb-valuation) được dùng trong @sec:tors-proof. N5, Chương 13 dựng đường cong trên $\mathbb{C}$ từ một dàn (@prop:ell-torus-curve), điều này cho $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$.
