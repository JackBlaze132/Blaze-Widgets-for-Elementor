/**
 * Blaze Flipbox click / touch / keyboard behaviour.
 *
 * Listeners are delegated on the document so the editor preview keeps working
 * after Elementor re-renders widget markup. Hover flipping is handled in CSS.
 */
( function () {
	'use strict';

	function closest( node, selector ) {
		if ( ! node || ! node.closest ) {
			return null;
		}
		return node.closest( selector );
	}

	function setFlipped( root, flipped ) {
		root.classList.toggle( 'is-flipped', flipped );
		root.classList.toggle( 'is-locked', flipped );

		var button = root.querySelector( '.blaze-flipbox__toggle' );
		if ( button ) {
			button.setAttribute( 'aria-pressed', flipped ? 'true' : 'false' );
		}
	}

	document.addEventListener( 'click', function ( event ) {
		var button = closest( event.target, '.blaze-flipbox__toggle' );
		if ( ! button ) {
			return;
		}

		var root = closest( button, '.blaze-flipbox' );
		if ( ! root ) {
			return;
		}

		event.preventDefault();
		setFlipped( root, ! root.classList.contains( 'is-flipped' ) );
	} );

	document.addEventListener( 'keydown', function ( event ) {
		if ( 'Escape' !== event.key && 'Esc' !== event.key ) {
			return;
		}

		var roots = document.querySelectorAll( '.blaze-flipbox.is-flipped' );
		Array.prototype.forEach.call( roots, function ( root ) {
			setFlipped( root, false );
		} );
	} );
} )();
