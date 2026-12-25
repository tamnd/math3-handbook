---
title: "Những gì C8 nhắc lại từ N4 và G4"
source: content/C8-classical-mechanics/00-front/03-c8-recall.md
source_hash: "3da0965c"
translator: agent
reviewed_by: ""
---

Cuốn sách này không định nghĩa lại những gì N4, G4 và phần còn lại của bao đóng của nó đã định nghĩa. Trang này liệt kê những gì nó nhắc lại, mỗi nhóm ý tưởng một đoạn ngắn, theo thứ tự các chương dùng chúng lần đầu. Mỗi đoạn nêu các nhãn của những cuốn trước, nên bạn có thể mở chính định nghĩa hay định lý đó. Trang này kết thúc bằng các hệ đi suốt cuốn sách. Một chương trình Python ngắn đã kiểm tra mọi con số của trang này.

## Dùng từ Chương 1 trở đi

**Dòng và tích phân đầu.** N4 đã chứng minh rằng $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ có một nghiệm cho mỗi giá trị ban đầu khi $\mathbf{f}$ là Lipschitz địa phương (@thm:exu-picard-lindelof). Các nghiệm tạo thành dòng $\varphi_t$ (@def:exu-flow, @thm:exu-flow), và các đường cong của nó là các quỹ đạo (@def:exu-orbit). Một điểm cân bằng là một không điểm của $\mathbf{f}$ (@def:foe-equilibrium). Một tích phân đầu là một hàm $H$ với $\nabla H \cdot \mathbf{f} = 0$, nên nó không đổi dọc theo mỗi nghiệm (@def:exu-first-integral). Chương nào cũng dùng các từ này.

**Khối lượng, tốc độ và chu kỳ.** Các cuốn sách phổ thông đo khối lượng (S4), tốc độ góc của một điểm quay (@def:rad-angular-speed) và chu kỳ của một hàm tuần hoàn (@def:wav-periodic). Chương 1 dùng chúng cho chuyển động của các điểm.

**Khối tâm và mômen quán tính.** N2 đã định nghĩa khối tâm của một vật có mật độ và mômen quán tính của nó đối với một trục (@def:centre-of-mass, @def:moment-of-inertia). Chương 1 dùng khối tâm của một hệ điểm, và Chương 6 dựng tensor quán tính từ các mômen.

**Trường bảo toàn.** Một trường $\mathbf{F}$ là bảo toàn khi $\mathbf{F} = \nabla f$ với một hàm $f$, hàm thế của nó (@def:conservative-field). Các tích phân đường của nó chỉ phụ thuộc vào hai đầu mút (@thm:conservative-iff-path-independent). Chương 1 lấy lực là $-\nabla U$ và chứng minh rằng năng lượng toàn phần không đổi.

**Hệ bảo toàn trong mặt phẳng.** N4 đã nghiên cứu $x'' = -V'(x)$ với thế năng $V$ của nó (@def:phpl-conservative). Năng lượng là một tích phân đầu (@thm:phpl-energy). Một quỹ đạo khép kín có chu kỳ cho bởi một tích phân (@prop:phpl-period), và một cực tiểu của $V$ là một tâm (@cor:phpl-minimum). Chân dung pha cho thấy các quỹ đạo của một hệ phẳng (@sec:lsys-planar). Một đường phân lưu là một quỹ đạo tiến đến một điểm yên ngựa (@sec:phpl-portraits). Các Chương 1, 7 và 10 dùng con lắc ở dạng này.

**Tích có hướng.** A1 đã định nghĩa $\mathbf{u} \times \mathbf{v}$ trong $\mathbb{R}^3$ (@def:cross-product). Chương 1 dùng nó để dựng mômen động lượng $M = m \, \mathbf{x} \times \mathbf{x}'$, và Chương 6 dùng nó để dựng vận tốc góc của một vật rắn.

**Các đường conic.** S24 đã định nghĩa đường elip bằng hai tiêu điểm của nó (@def:con-ellipse), tâm sai bằng một tiêu điểm và một đường chuẩn (@def:fdx-conic), và phương trình cực $r = ep/(1 - e \cos\theta)$ của một đường conic có một tiêu điểm ở cực (@thm:plr-conic). Chương 1 tìm ra quỹ đạo Kepler ở dạng này. Chương 3 dùng đường xicloit (@def:pmc-cycloid) và các đường cong tham số (@def:pmc-curve).

**Phương pháp Runge-Kutta.** N4 đã cho phương pháp cổ điển bậc 4 (@alg:foe-rk4, @prop:dep-rk4-order). Các chương trình của các Chương 1, 2 và 4 dùng nó, và Chương 8 so sánh nó với các phương pháp symplectic.

## Dùng từ Chương 2 trở đi

**Đa tạp con và tập mức.** Một giá trị chính quy $c$ của $F$ là một giá trị mà tại đó $dF$ là toàn ánh ở mỗi điểm của $F^{-1}(c)$ (@def:sie-regular-value). Khi đó $F^{-1}(c)$ là một đa tạp con nhúng (@def:sie-embedded-submanifold, @thm:sie-regular-level-set). Một điểm mà ở đó $dF$ không toàn ánh là một điểm tới hạn của ánh xạ trơn (@def:sie-critical-point). Chương 2 biến các vị trí của một hệ có ràng buộc thành một tập mức, và Chương 10 biến các tập mức của các tích phân thành các xuyến.

**Nhân tử Lagrange.** N2 đã định nghĩa các nhân tử Lagrange và hàm Lagrange của một bài toán có ràng buộc (@def:lagrange-multiplier) và chứng minh quy tắc nhân tử cho nhiều ràng buộc (@thm:lagrange-several-constraints). Hàm Lagrange không phải là Lagrangian của Chương 2. Chương 2 đọc các nhân tử như các lực của ràng buộc, và Chương 3 dùng chúng cho các bài toán biến phân có ràng buộc.

**Phân thớ tiếp xúc và đối tiếp xúc.** Phân thớ tiếp xúc $TM$ chứa các vận tốc tại mọi điểm của $M$ (@def:tgt-tangent-bundle). Không gian đối tiếp xúc $T_p^*M$ là đối ngẫu của $T_pM$, và các phần tử của nó là các đối vectơ (@def:tgt-cotangent-space). Chúng tạo thành phân thớ đối tiếp xúc $T^*M$ (@def:tgt-cotangent-bundle). Lagrangian sống trên $TQ$ trong Chương 2, và hàm Hamilton sống trên $T^*Q$ trong Chương 7.

**Mêtric và trường Killing.** Một mêtric Riemann là một tích trong trơn trên mỗi không gian tiếp xúc (@def:tlie-riemannian-metric). Đạo hàm Lie đo sự thay đổi của một tensor dọc theo một dòng (@def:tlie-lie-derivative), và một trường Killing giữ nguyên mêtric (@def:tlie-killing). Động năng của Chương 2 là một mêtric trên $Q$. Chương 3 dùng các độ dài của nó, và Chương 5 dùng các trường Killing của nó.

**Định lý Frobenius.** Một phân bố là đối hợp khi móc của hai trường của nó lại nằm trong nó (@def:frb-involutive). Định lý Frobenius nói rằng điều này đúng khi và chỉ khi phân bố khả tích (@def:frb-integrable, @thm:frb-frobenius). Chương 2 dùng định lý này để phân biệt ràng buộc trên vận tốc với ràng buộc trên vị trí, và Chương 10 dùng lại nó.

## Dùng từ Chương 3 trở đi

**Điểm tới hạn và hàm lồi.** N2 đã định nghĩa điểm tới hạn trong $\mathbb{R}^n$ (@def:critical-point) và hàm lồi (@def:convex-function-rn), và cho phép thử đạo hàm cấp hai (@thm:second-derivative-test-rn). Chương 3 hỏi khi nào một điểm tới hạn của tác dụng là một cực tiểu. Chương 7 dùng tính lồi cho ánh xạ Legendre, và Chương 10 dùng mặt xuyến của N2 (@sec:surf-parametrized).

## Dùng từ Chương 4 trở đi

**Tuyến tính hóa.** Phép tuyến tính hóa tại một điểm cân bằng $\mathbf{p}$ là $\mathbf{y}' = D\mathbf{f}(\mathbf{p}) \mathbf{y}$ (@def:lzn-linearization). Nó quyết định chân dung gần một điểm cân bằng hyperbolic (@thm:lzn-hartman-grobman), nhưng không quyết định tại một tâm (@prop:lzn-center-fails). Chương 4 tuyến tính hóa tại một cực tiểu của thế năng, và Chương 6 tại một phép quay đều.

**Sự ổn định.** N4 đã định nghĩa một điểm cân bằng ổn định (@def:lyap-stable) và chứng minh các định lý Lyapunov và Chetaev (@thm:lyap-stability, @thm:lyap-chetaev). N4 đã định nghĩa một hệ Hamilton trong $\mathbb{R}^{2m}$ là $\mathbf{x}' = J \nabla H(\mathbf{x})$ và chứng minh rằng $H$ là một tích phân đầu (@def:lyap-hamiltonian, @prop:lyap-hamiltonian). Các Chương 4, 6 và 7 dùng cả hai.

**Hệ tuyến tính trong mặt phẳng.** Vết và định thức quyết định kiểu của gốc tọa độ của $\mathbf{x}' = A\mathbf{x}$ (@thm:lsys-classification), với tâm và điểm yên ngựa là hai trường hợp (@def:lsys-center, @def:lsys-saddle). Biên độ của một dao động tử cưỡng bức có một đường cong cộng hưởng (@prop:lsys-resonance). Các Chương 4 và 11 dùng các sự kiện này.

**Lý thuyết Floquet.** Một hệ tuyến tính tuần hoàn có một ma trận đơn đạo (@def:lvar-monodromy) và các nhân tử Floquet (@thm:lvar-floquet, @def:lvar-floquet-multiplier). Phương trình Hill ổn định khi vết có $|\Delta| < 2$ và không ổn định khi $|\Delta| > 2$ (@thm:lvar-hill). Phương trình Mathieu có một biểu đồ ổn định (@alg:lvar-mathieu-chart). Chương 4 dùng chúng cho cộng hưởng tham số.

**Ma trận đối xứng.** Một ma trận đối xứng thực có một cơ sở trực chuẩn gồm các vectơ riêng (@thm:spectral-real), các trục chính của nó (@cor:principal-axes). Thương Rayleigh nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất (@def:rayleigh-quotient, @thm:rayleigh). Chương 4 dùng chúng để tìm các dao động chuẩn, và Chương 6 để tìm các mômen quán tính chính.

**Các dạng của đại số tuyến tính.** A2 đã định nghĩa ký số của một dạng đối xứng (@def:form-signature) và chứng minh rằng một dạng thay phiên có một cơ sở symplectic, nên hạng của nó là chẵn (@def:form-symplectic-basis, @thm:form-symplectic-basis). Chương 4 dùng ký số, và Chương 8 dùng cơ sở symplectic cho trường hợp tuyến tính của định lý Darboux.

**Sóng.** S19 đã đặt tên cho biên độ và hàm sin tổng quát (@def:wav-amplitude, @def:wav-sinusoid). Chương 4 viết mỗi dao động chuẩn dưới dạng một hàm sin tổng quát.

## Dùng từ Chương 5 trở đi

**Nhóm Lie.** G4 đã định nghĩa nhóm Lie (@def:lgp-lie-group), đại số Lie (@def:lgp-lie-algebra), nhóm con một tham số (@def:lgp-one-parameter-subgroup) và ánh xạ mũ (@def:lgp-exponential). Một tác động trơn của $G$ trên $M$ (@def:lgp-smooth-action) biến mỗi phần tử của đại số Lie thành một trường trên $M$, phần tử sinh vô cùng bé của nó (@sec:lgp-actions). Đại số Lie của $SO(3)$ là $\mathbb{R}^3$ với tích có hướng (@prop:lgp-so3-cross). Công thức Rodrigues cho ánh xạ mũ của nó (@prop:lgp-rodrigues), và $S^3$ phủ $SO(3)$ hai lần (@thm:lgp-su2-so3). Chương 5 dựng các ánh xạ động lượng trên những điều này, và Chương 6 dùng chúng để quay các vật rắn.

## Dùng từ Chương 7 trở đi

**Thể tích trong không gian pha.** Phương trình biến phân là phép tuyến tính hóa dọc theo một nghiệm (@def:dep-variational). Công thức Liouville cho $\det D\varphi_t$ dưới dạng hàm mũ của tích phân của độ phân kỳ (@thm:dep-liouville), nên một dòng có độ phân kỳ bằng không giữ nguyên thể tích (@prop:dep-volume). Chương 7 chứng minh định lý Liouville từ đó, và Chương 8 dùng lại phương trình biến phân.

**Dạng vi phân và dạng symplectic.** G4 đã định nghĩa phép nhân trong (@def:dfm-interior-product) và chứng minh công thức Cartan $\mathcal{L}_X = d \, i_X + i_X \, d$ trên các dạng (@thm:dfm-cartan). Trên $T^*M$ nó dựng 1-dạng chính tắc (@def:dfm-tautological-form) và dạng symplectic (@def:dfm-symplectic-form). Trường vectơ Hamilton được xác định bởi $i_{X_H}\omega = dH$ (@def:dfm-hamiltonian-field), và dòng của nó giữ nguyên $H$ và $\omega$ (@thm:dfm-hamiltonian-flow). Các Chương 7, 8 và 10 dựa vào các sự kiện này.

**Tích phân.** Một dạng thể tích là một dạng bậc cao nhất không có không điểm (@def:stk-volume-form). Định lý Stokes nói rằng $\int_M d\omega = \int_{\partial M} \omega$ (@thm:stk-stokes). Nhóm de Rham $H^1(T^2)$ có cơ sở $[d\theta], [d\varphi]$ (@def:drc-de-rham-group, @prop:drc-torus). Chương 7 dùng thể tích Liouville, và Chương 10 dùng các biến tác dụng dưới dạng tích phân trên các chu trình.

**Trường vectơ và dòng.** G4 đã dựng dòng của một trường vectơ (@def:vff-flow) và chứng minh rằng một trường trên một đa tạp compact là đầy đủ (@def:vff-complete, @thm:vff-compact-complete). Dòng Kronecker trên xuyến là trù mật khi hệ số góc là số vô tỉ (@prop:vff-kronecker). Hai trường đầy đủ có móc bằng không khi và chỉ khi các dòng của chúng giao hoán (@def:vff-lie-bracket, @thm:vff-commuting-flows). Gần một điểm mà ở đó một trường khác không, một bản đồ biến nó thành $\partial/\partial x^1$ (@thm:vff-flow-box). Các Chương 7, 8 và 10 dùng các sự kiện này.

## Dùng từ Chương 10 trở đi

**Quỹ đạo tuần hoàn.** N4 đã định nghĩa các quỹ đạo tuần hoàn (@def:pbt-periodic-orbit) và ánh xạ Poincaré của một quỹ đạo tuần hoàn (@def:pbt-poincare-map). Các Chương 10 và 11 dùng chúng, và Chương 11 vẽ ánh xạ Poincaré của rôto bị kích.

## Các hệ xuyên suốt

Sáu hệ đi suốt cuốn sách.

- **Con lắc** $H = p^2/2 - \cos q$. Với biên độ $\pi/2$, chu kỳ của nó là $4K = 7.416299$, với $K = 1.854075$, so với $2\pi = 6.283185$ khi lắc nhỏ. Đường phân lưu $p = \pm 2\cos(q/2)$ của nó bao quanh diện tích 16, nên tác dụng trên đó là $16/(2\pi) = 8/\pi = 2.546479$. Các Chương 1, 2, 3, 4, 7, 8, 10 và 11 dùng nó.
- **Dao động tử điều hòa** $H = (p^2 + q^2)/2$. Mọi chuyển động của nó có chu kỳ $2\pi$. Các Chương 3, 4, 5, 7, 8, 9, 10 và 11 dùng nó.
- **Quỹ đạo Kepler** với $GM = 1$, bắt đầu ở khoảng cách 1 với tốc độ 1.2 theo hướng vuông góc. Nó có năng lượng $E = -0.28$, bán trục lớn $a = -1/(2E) = 1.785714$ và tâm sai $e = 0.44$. Chu kỳ của nó là $2\pi a^{3/2} = 14.9933$. Khoảng cách của nó đến tâm chạy từ $a(1 - e) = 1$ đến $a(1 + e) = 2.571429$. Các Chương 1, 3, 5, 7, 8, 9 và 10 dùng nó.
- **Con lắc kép** với các khối lượng bằng nhau, các độ dài bằng nhau và $g/l = 1$. Không gian cấu hình của nó là xuyến $T^2$. Gần vị trí thấp nhất, các tần số chuẩn của nó là 0.765367 và 1.847759, các nghiệm của $\nu^2 = 2 \mp \sqrt{2}$. Các Chương 2, 4 và 10 dùng nó.
- **Vật rắn tự do** với các mômen chính $(I_1, I_2, I_3) = (1, 2, 3)$. Không gian cấu hình của nó là $SO(3)$. Các phép quay quanh các trục của mômen nhỏ nhất và mômen lớn nhất là ổn định. Một phép quay với vận tốc góc 1 quanh trục giữa thì không: các sai số nhỏ tăng như $e^{0.577350 \, t}$, trong đó $0.577350 = 1/\sqrt{3}$. Các Chương 2, 6 và 10 dùng nó.
- **Con lắc cầu**, một điểm trên một mặt cầu dưới tác dụng của trọng lực. Không gian cấu hình của nó là mặt cầu $S^2$, và năng lượng cùng mômen động lượng $M_z$ quanh trục thẳng đứng là các tích phân của nó. Các Chương 2, 5 và 7 dùng nó.
