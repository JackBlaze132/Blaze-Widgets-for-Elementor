<?php
/**
 * Blaze Flipbox Support Widget.
 *
 * Provides the assets and the accessible flip trigger used by the
 * blaze-flipbox Elementor layout template. It is intentionally not shown in
 * the Elementor panel: the template already contains an instance of it.
 *
 * @package BlazeWidgets\Widgets
 */

namespace BlazeWidgets\Widgets;

use BlazeWidgets\Widgets\Base\Base_Widget;

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Class Flipbox_Support
 */
final class Flipbox_Support extends Base_Widget {

	/**
	 * Widget name.
	 *
	 * @return string
	 */
	public function get_name(): string {
		return 'blaze-flipbox-support';
	}

	/**
	 * Widget title.
	 *
	 * @return string
	 */
	public function get_title(): string {
		return esc_html__( 'Blaze Flipbox Helper', 'blaze-widgets-for-elementor' );
	}

	/**
	 * Widget icon.
	 *
	 * @return string
	 */
	public function get_icon(): string {
		return 'eicon-flip-box';
	}

	/**
	 * Keep the helper out of the panel; it is shipped inside the layout template.
	 *
	 * @return bool
	 */
	public function show_in_panel(): bool {
		return false;
	}

	/**
	 * Styles required by the flipbox layout template.
	 *
	 * @return array<int, string>
	 */
	public function get_style_depends(): array {
		return [ 'blaze-widgets-flipbox' ];
	}

	/**
	 * Scripts required by the flipbox layout template.
	 *
	 * @return array<int, string>
	 */
	public function get_script_depends(): array {
		return [ 'blaze-widgets-flipbox' ];
	}

	/**
	 * No controls: the helper only supplies markup and asset dependencies.
	 *
	 * @return void
	 */
	protected function register_controls(): void {
	}

	/**
	 * Render the flip trigger.
	 *
	 * @return void
	 */
	protected function render(): void {
		?>
		<button class="blaze-flipbox__toggle" type="button" aria-pressed="false" aria-label="<?php echo esc_attr__( 'Flip card', 'blaze-widgets-for-elementor' ); ?>">
			<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
				<path d="M20 11a8 8 0 0 0-14.9-3M4 4v4h4" />
				<path d="M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4" />
			</svg>
		</button>
		<?php
	}

	/**
	 * Live template for the Elementor editor preview.
	 *
	 * @return void
	 */
	protected function content_template(): void {
		?>
		<button class="blaze-flipbox__toggle" type="button" aria-pressed="false" aria-label="<?php echo esc_attr__( 'Flip card', 'blaze-widgets-for-elementor' ); ?>">
			<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
				<path d="M20 11a8 8 0 0 0-14.9-3M4 4v4h4" />
				<path d="M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4" />
			</svg>
		</button>
		<?php
	}
}
